from django import forms
from django.utils import timezone

from tasks.models import Subject, Task
from tasks.services import WipLimitExceeded, ensure_wip_allows


class DateInput(forms.DateInput):
    input_type = "date"

    def __init__(self, **kwargs):
        kwargs.setdefault("format", "%Y-%m-%d")
        super().__init__(**kwargs)


class TaskForm(forms.ModelForm):
    """Create / edit a task. Enforces the deadline and WIP-limit rules."""

    class Meta:
        model = Task
        fields = (
            "title",
            "subject",
            "kind",
            "priority",
            "status",
            "due_date",
            "estimated_hours",
            "description",
        )
        widgets = {
            "title": forms.TextInput(
                attrs={"placeholder": "e.g. Finish the ERD for the Databases lab", "autofocus": True}
            ),
            "due_date": DateInput(),
            "estimated_hours": forms.NumberInput(attrs={"min": 1, "max": 100}),
            "description": forms.Textarea(
                attrs={"rows": 4, "placeholder": "Notes, links, what 'done' means for this task…"}
            ),
        }

    def __init__(self, *args, user, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)
        # A student may only pick one of *their own* subjects (data isolation).
        self.fields["subject"].queryset = Subject.objects.filter(owner=user)
        self.fields["subject"].empty_label = "— No subject —"

    def clean_title(self):
        title = self.cleaned_data["title"].strip()
        if not title:
            raise forms.ValidationError("The title cannot be empty.")
        return title

    def clean_due_date(self):
        due = self.cleaned_data.get("due_date")
        if due is None:
            return due
        is_new = self.instance.pk is None
        changed = "due_date" in self.changed_data
        # A NEW deadline cannot be set in the past; an existing overdue task keeps its date.
        if (is_new or changed) and due < timezone.localdate():
            raise forms.ValidationError("The due date cannot be in the past.")
        return due

    def clean(self):
        cleaned = super().clean()
        status = cleaned.get("status")
        if status:
            try:
                ensure_wip_allows(self.user, status, self.instance if self.instance.pk else None)
            except WipLimitExceeded as exc:
                self.add_error("status", str(exc))
        return cleaned

    def save(self, commit=True):
        task = super().save(commit=False)
        task.owner = self.user
        if commit:
            task.save()
        return task


class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ("name", "color")
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "e.g. Team Project of IT Systems"}),
            "color": forms.TextInput(attrs={"type": "color"}),
        }

    def __init__(self, *args, user, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

    def clean_name(self):
        name = self.cleaned_data["name"].strip()
        if not name:
            raise forms.ValidationError("The name cannot be empty.")
        duplicates = Subject.objects.filter(owner=self.user, name__iexact=name)
        if self.instance.pk:
            duplicates = duplicates.exclude(pk=self.instance.pk)
        if duplicates.exists():
            raise forms.ValidationError("You already have a subject with this name.")
        return name

    def save(self, commit=True):
        subject = super().save(commit=False)
        subject.owner = self.user
        if commit:
            subject.save()
        return subject


class TaskFilterForm(forms.Form):
    """GET filters on the task list. All fields are optional."""

    DUE_CHOICES = [
        ("", "Any deadline"),
        ("overdue", "Overdue"),
        ("week", "Due in the next 7 days"),
        ("none", "No deadline"),
    ]
    SORT_CHOICES = [
        ("deadline", "Sort: deadline"),
        ("priority", "Sort: priority"),
        ("newest", "Sort: newest"),
        ("title", "Sort: title A–Z"),
    ]

    q = forms.CharField(
        required=False, label="Search", widget=forms.TextInput(attrs={"placeholder": "Search tasks…", "type": "search"})
    )
    status = forms.ChoiceField(required=False, choices=[("", "Any status"), *Task.Status.choices])
    subject = forms.ModelChoiceField(required=False, queryset=Subject.objects.none(), empty_label="Any subject")
    priority = forms.TypedChoiceField(
        required=False, coerce=int, empty_value=None, choices=[("", "Any priority"), *Task.Priority.choices]
    )
    kind = forms.ChoiceField(required=False, choices=[("", "Any type"), *Task.Kind.choices])
    due = forms.ChoiceField(required=False, choices=DUE_CHOICES)
    sort = forms.ChoiceField(required=False, choices=SORT_CHOICES)

    def __init__(self, *args, user, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["subject"].queryset = Subject.objects.filter(owner=user)

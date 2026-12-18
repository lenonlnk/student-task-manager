/* Kanban board: drag & drop (mouse) + move buttons (keyboard / touch).
   Every move is validated by the server (POST /api/tasks/<id>/status/), which
   enforces the WIP limit and answers 409 when the limit would be exceeded. */
(function () {
  "use strict";

  var board = document.querySelector(".board");
  if (!board) return;

  var LABELS = { todo: "To do", in_progress: "In progress", done: "Done" };

  function columnFor(status) {
    return board.querySelector('.column[data-status="' + status + '"]');
  }

  function refreshCounts(wip) {
    board.querySelectorAll(".column").forEach(function (col) {
      var n = col.querySelectorAll(".card").length;
      var counter = col.querySelector(".count");
      if (counter) counter.textContent = n;
      var empty = col.querySelector(".column-empty");
      if (empty) empty.hidden = n > 0;
    });
    if (wip) {
      var badge = board.querySelector(".wip");
      var col = columnFor("in_progress");
      var atLimit = wip.count >= wip.limit;
      if (badge) {
        badge.textContent = "WIP " + wip.count + " / " + wip.limit;
        badge.classList.toggle("at-limit", atLimit);
      }
      if (col) col.classList.toggle("at-limit", atLimit);
    }
  }

  // Re-draw the deadline badge with the server's answer (built with textContent, never innerHTML).
  function updateBadge(card, badge) {
    var holder = card.querySelector(".due");
    if (!holder || !badge) return;
    var el = document.createElement("span");
    el.className = "badge badge-" + badge.css;
    if (badge.icon) {
      var icon = document.createElement("span");
      icon.setAttribute("aria-hidden", "true");
      icon.textContent = badge.icon + " ";
      el.appendChild(icon);
    }
    el.appendChild(document.createTextNode(badge.label));
    holder.replaceChildren(el);
  }

  function reject(column, message) {
    column.classList.remove("rejected");
    void column.offsetWidth; // restart the CSS animation
    column.classList.add("rejected");
    window.stm.toast(message, "error");
  }

  function moveCard(card, status) {
    var target = columnFor(status);
    if (!target || card.closest(".column") === target) return;
    fetch(card.dataset.url, {
      method: "POST",
      credentials: "same-origin",
      headers: { "Content-Type": "application/json", "X-CSRFToken": window.stm.csrfToken() },
      body: JSON.stringify({ status: status })
    })
      .then(function (res) { return res.json().then(function (data) { return { res: res, data: data }; }); })
      .then(function (r) {
        if (!r.res.ok) {
          reject(target, r.data.error || "This move is not allowed.");
          refreshCounts(r.data.wip);
          return;
        }
        var list = target.querySelector(".cards");
        if (status === "done") list.prepend(card); else list.appendChild(card);
        updateBadge(card, r.data.task.badge);
        refreshCounts(r.data.wip);
        window.stm.toast("Moved “" + r.data.task.title + "” to " + LABELS[status] + ".");
        var title = card.querySelector(".card-title");
        if (title) title.focus({ preventScroll: true });
      })
      .catch(function () {
        window.stm.toast("Network error — the task was not moved.", "error");
      });
  }

  // Drag & drop (HTML5 API)
  board.addEventListener("dragstart", function (e) {
    var card = e.target.closest(".card");
    if (!card) return;
    card.classList.add("dragging");
    e.dataTransfer.effectAllowed = "move";
    e.dataTransfer.setData("text/plain", card.id);
  });
  board.addEventListener("dragend", function (e) {
    var card = e.target.closest(".card");
    if (card) card.classList.remove("dragging");
    board.querySelectorAll(".drag-over").forEach(function (c) { c.classList.remove("drag-over"); });
  });
  board.querySelectorAll(".column").forEach(function (column) {
    column.addEventListener("dragover", function (e) {
      e.preventDefault();
      e.dataTransfer.dropEffect = "move";
      column.classList.add("drag-over");
    });
    column.addEventListener("dragleave", function (e) {
      if (!column.contains(e.relatedTarget)) column.classList.remove("drag-over");
    });
    column.addEventListener("drop", function (e) {
      e.preventDefault();
      column.classList.remove("drag-over");
      var card = document.getElementById(e.dataTransfer.getData("text/plain"));
      if (card) moveCard(card, column.dataset.status);
    });
  });

  // Buttons on each card (accessible alternative to drag & drop)
  board.addEventListener("click", function (e) {
    var btn = e.target.closest("button[data-move]");
    if (!btn) return;
    moveCard(btn.closest(".card"), btn.dataset.move);
  });
})();

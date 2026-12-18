/* Small helpers shared by all pages (no framework, no build step). */
(function () {
  "use strict";

  // Dismissible flash messages; success messages fade out on their own.
  document.querySelectorAll(".message").forEach(function (msg) {
    var close = msg.querySelector(".message-close");
    if (close) close.addEventListener("click", function () { msg.remove(); });
    if (msg.classList.contains("message-success")) {
      setTimeout(function () { msg.remove(); }, 6000);
    }
  });

  // window.stm.toast("text", "error") — accessible toast in an aria-live region.
  function toast(text, kind) {
    var region = document.querySelector(".toast-region");
    if (!region) return;
    var el = document.createElement("div");
    el.className = "toast" + (kind ? " " + kind : "");
    el.textContent = text;
    region.appendChild(el);
    setTimeout(function () { el.remove(); }, kind === "error" ? 6000 : 3500);
  }

  function csrfToken() {
    var meta = document.querySelector('meta[name="csrf-token"]');
    return meta ? meta.getAttribute("content") : "";
  }

  window.stm = { toast: toast, csrfToken: csrfToken };
})();

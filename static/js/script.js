(function () {
  "use strict";

  const STORAGE_KEY = "canteenos-theme";

  function initTheme() {
    const saved = localStorage.getItem(STORAGE_KEY);
    const prefersLight = window.matchMedia("(prefers-color-scheme: light)").matches;
    const theme = saved || (prefersLight ? "light" : "dark");
    document.documentElement.setAttribute("data-theme", theme);
  }

  function toggleTheme() {
    const root = document.documentElement;
    const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
    root.setAttribute("data-theme", next);
    localStorage.setItem(STORAGE_KEY, next);
  }

  function initThemeButtons() {
    document.querySelectorAll("#themeToggle, .theme-toggle").forEach((btn) => {
      btn.addEventListener("click", toggleTheme);
    });
  }

  function initSidebar() {
    const sidebar = document.getElementById("sidebar");
    const backdrop = document.getElementById("sidebarBackdrop");
    const openBtn = document.getElementById("sidebarOpen");
    if (!sidebar) return;

    function open() {
      sidebar.classList.add("is-open");
      if (backdrop) {
        backdrop.hidden = false;
      }
    }

    function close() {
      sidebar.classList.remove("is-open");
      if (backdrop) {
        backdrop.hidden = true;
      }
    }

    openBtn?.addEventListener("click", open);
    backdrop?.addEventListener("click", close);
    window.addEventListener("resize", () => {
      if (window.innerWidth > 900) close();
    });
  }

  function initToasts() {
    document.querySelectorAll(".toast.auto-hide").forEach((toast, i) => {
      setTimeout(() => {
        toast.style.opacity = "0";
        toast.style.transform = "translateX(20px)";
        toast.style.transition = "opacity 0.4s, transform 0.4s";
        setTimeout(() => toast.remove(), 400);
      }, 4000 + i * 500);
    });
  }

  function initTableSearch() {
    document.querySelectorAll("[data-table-search]").forEach((input) => {
      const tableId = input.getAttribute("data-table-search");
      const table = document.getElementById(tableId);
      if (!table) return;

      input.addEventListener("input", () => {
        const q = input.value.toLowerCase().trim();
        table.querySelectorAll("tbody tr").forEach((row) => {
          const text = row.textContent.toLowerCase();
          row.style.display = text.includes(q) ? "" : "none";
        });
      });
    });
  }

  function initModals() {
    document.querySelectorAll("[data-modal-open]").forEach((trigger) => {
      const id = trigger.getAttribute("data-modal-open");
      const modal = document.getElementById(id);
      if (!modal) return;

      trigger.addEventListener("click", (e) => {
        e.preventDefault();
        modal.classList.add("is-open");
        modal.setAttribute("aria-hidden", "false");
      });
    });

    document.querySelectorAll("[data-modal-close]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const modal = btn.closest(".modal");
        if (modal) {
          modal.classList.remove("is-open");
          modal.setAttribute("aria-hidden", "true");
        }
      });
    });

    document.querySelectorAll(".modal__backdrop").forEach((backdrop) => {
      backdrop.addEventListener("click", () => {
        const modal = backdrop.closest(".modal");
        if (modal) {
          modal.classList.remove("is-open");
          modal.setAttribute("aria-hidden", "true");
        }
      });
    });
  }

  function initEtaRings() {
    document.querySelectorAll("[data-eta-max]").forEach((el) => {
      const eta = parseFloat(el.getAttribute("data-eta")) || 0;
      const max = parseFloat(el.getAttribute("data-eta-max")) || 30;
      const pct = Math.max(8, Math.min(100, 100 - (eta / max) * 100));
      el.style.setProperty("--eta-pct", pct + "%");
    });
  }

  function initStaggerCards() {
    document.querySelectorAll(".menu-grid .menu-card, .grid .card").forEach((card, i) => {
      card.style.animationDelay = Math.min(i * 0.04, 0.4) + "s";
      card.classList.add("page-enter");
    });
  }

  function confirmAction(message) {
    return window.confirm(message || "Are you sure?");
  }

  document.querySelectorAll("[data-confirm]").forEach((el) => {
    el.addEventListener("click", (e) => {
      const msg = el.getAttribute("data-confirm");
      if (!confirmAction(msg)) {
        e.preventDefault();
      }
    });
  });

  initTheme();
  initThemeButtons();
  initSidebar();
  initToasts();
  initTableSearch();
  initModals();
  initEtaRings();
  initStaggerCards();

  window.confirmAction = confirmAction;
  window.toggleRoom = function toggleRoom() {
    const role = document.querySelector('input[name="role"]:checked')?.value;
    const roomField = document.getElementById("roomField");
    if (roomField) {
      roomField.classList.toggle("hidden", role !== "faculty");
    }
  };
})();

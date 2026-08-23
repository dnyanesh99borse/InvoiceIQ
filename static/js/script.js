/**
 * Freight & Invoice Intelligence Portal — front-end behaviors
 * - Sidebar toggle (mobile)
 * - Form validation
 * - Loading spinner on submit
 * - Reset helpers
 */

(function () {
  "use strict";

  document.addEventListener("DOMContentLoaded", function () {
    initSidebar();
    initForms();
  });

  function initSidebar() {
    var toggle = document.getElementById("sidebarToggle");
    var sidebar = document.getElementById("sidebar");
    var overlay = document.getElementById("sidebarOverlay");

    if (!toggle || !sidebar || !overlay) {
      return;
    }

    function closeSidebar() {
      sidebar.classList.remove("open");
      overlay.classList.remove("show");
    }

    function openSidebar() {
      sidebar.classList.add("open");
      overlay.classList.add("show");
    }

    toggle.addEventListener("click", function () {
      if (sidebar.classList.contains("open")) {
        closeSidebar();
      } else {
        openSidebar();
      }
    });

    overlay.addEventListener("click", closeSidebar);

    // Close drawer after navigating on small screens
    sidebar.querySelectorAll(".nav-link").forEach(function (link) {
      link.addEventListener("click", function () {
        if (window.innerWidth < 992) {
          closeSidebar();
        }
      });
    });
  }

  function initForms() {
    var forms = document.querySelectorAll(".prediction-form");
    var overlay = document.getElementById("loadingOverlay");

    forms.forEach(function (form) {
      form.addEventListener("submit", function (event) {
        if (!form.checkValidity()) {
          event.preventDefault();
          event.stopPropagation();
          form.classList.add("was-validated");
          return;
        }

        // Show loading spinner while the request is in flight
        if (overlay) {
          overlay.hidden = false;
        }
      });

      // Bootstrap-style live validation feedback
      form.querySelectorAll("input[required]").forEach(function (input) {
        input.addEventListener("input", function () {
          if (input.checkValidity()) {
            input.classList.remove("is-invalid");
            input.classList.add("is-valid");
          } else {
            input.classList.remove("is-valid");
          }
        });
      });
    });

    // Explicit reset buttons (clear validation classes too)
    ["resetInvoiceForm", "resetFreightForm"].forEach(function (id) {
      var btn = document.getElementById(id);
      if (!btn) {
        return;
      }
      btn.addEventListener("click", function () {
        var form = btn.closest("form");
        if (!form) {
          return;
        }
        window.setTimeout(function () {
          form.classList.remove("was-validated");
          form.querySelectorAll(".is-valid, .is-invalid").forEach(function (el) {
            el.classList.remove("is-valid", "is-invalid");
          });
        }, 0);
      });
    });
  }
})();

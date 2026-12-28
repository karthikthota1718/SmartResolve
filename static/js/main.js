/* =========================================
   SMARTRESOLVE - MAIN JAVASCRIPT
   Version: 2.0
========================================= */

document.addEventListener("DOMContentLoaded", function () {

    /* =====================================
       1. AUTO DISMISS DJANGO MESSAGES
    ===================================== */

    const alerts = document.querySelectorAll(".messages-container .alert");

    alerts.forEach(function (alert) {

        setTimeout(function () {

            alert.style.transition = "opacity 0.4s ease";
            alert.style.opacity = "0";

            setTimeout(function () {
                alert.remove();
            }, 400);

        }, 5000);

    });


    /* =====================================
       2. USERNAME INPUT NORMALIZATION
    ===================================== */

    const username = document.getElementById("id_username");

    if (username) {

        username.addEventListener("input", function () {

            this.value = this.value
                .toLowerCase()
                .replace(/[^a-z0-9]/g, '');

        });

    }


    /* =====================================
       3. EMAIL INPUT NORMALIZATION
    ===================================== */

    const email = document.getElementById("id_email");

    if (email) {

        email.addEventListener("input", function () {

            this.value = this.value.toLowerCase();

        });

    }


    /* =====================================
       4. MOBILE NAVIGATION ACCESSIBILITY
    ===================================== */

    const navLinks = document.querySelectorAll(".nav-link");

    navLinks.forEach(function (link) {

        link.addEventListener("click", function () {

            navLinks.forEach(function (item) {
                item.classList.remove("active");
            });

            this.classList.add("active");

        });

    });

});
// =====================================
// SMARTRESOLVE - BROWSER HISTORY SECURITY
// =====================================

window.addEventListener("pageshow", function (event) {

    // Detect page restored from browser back/forward cache
    if (event.persisted) {
        window.location.reload();
    }

});
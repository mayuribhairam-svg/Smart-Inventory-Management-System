/* =========================================================
   SmartStock — Alerts Page JavaScript
   ========================================================= */

document.addEventListener("DOMContentLoaded", function () {

    // Active sidebar
    document.querySelectorAll(".sidebar a[data-page]").forEach(function (link) {

        if (link.dataset.page === "alerts") {
            link.classList.add("active");
        }

    });


    // Load saved user data
    const name = localStorage.getItem("userName");
    const photo = localStorage.getItem("userPhoto");
    const role = localStorage.getItem("userRole") || "Administrator";


    // User name
    const userName = document.getElementById("userName");

    if (userName && name) {
        userName.innerText = name;
    }


    // User photo
    const userPhoto = document.getElementById("userPhoto");

    if (userPhoto) {
        userPhoto.src = photo || "https://via.placeholder.com/45";
    }


    // User role
    const userRole = document.getElementById("userRole");

    if (userRole) {
        userRole.innerText = role;
    }

});
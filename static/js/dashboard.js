/* =========================================================
   SmartStock — Dashboard JavaScript
   ========================================================= */

document.addEventListener("DOMContentLoaded", function () {

    // =========================================
    // Active Dashboard Menu
    // =========================================

    document
        .querySelectorAll(".sidebar a[data-page]")
        .forEach(function (link) {

            if (link.dataset.page === "dashboard") {
                link.classList.add("active");
            }

        });


    // =========================================
    // Load User Profile Data
    // =========================================

    const name = localStorage.getItem("userName");

    const photo = localStorage.getItem("userPhoto");

    const role =
        localStorage.getItem("userRole") ||
        "Administrator";


    // =========================================
    // User Name
    // =========================================

    const userName =
        document.getElementById("userName");

    if (userName && name) {
        userName.innerText = name;
    }


    // =========================================
    // User Photo
    // =========================================

    const userPhoto =
        document.getElementById("userPhoto");

    if (userPhoto) {

        if (photo) {
            userPhoto.src = photo;
        } else {
            userPhoto.src =
                "https://via.placeholder.com/45";
        }

    }


    // =========================================
    // User Role
    // =========================================

    const userRole =
        document.getElementById("userRole");

    if (userRole) {
        userRole.innerText = role;
    }

});
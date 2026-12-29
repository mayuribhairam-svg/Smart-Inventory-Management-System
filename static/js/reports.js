// ================= ACTIVE SIDEBAR =================

document
    .querySelectorAll('.sidebar a[data-page]')
    .forEach(a => {

        if (a.dataset.page === 'reports') {
            a.classList.add('active');
        }

    });


// ================= LOAD USER DATA =================

window.addEventListener("DOMContentLoaded", () => {

    const name =
        localStorage.getItem("userName");

    const photo =
        localStorage.getItem("userPhoto");

    const role =
        localStorage.getItem("userRole") ||
        "Administrator";


    // USER NAME

    if (name) {

        document
            .getElementById("userName")
            .innerText = name;

    }


    // PROFILE PHOTO

    document
        .getElementById("userPhoto")
        .src =
        photo ||
        "https://via.placeholder.com/45";


    // USER ROLE

    document
        .getElementById("userRole")
        .innerText = role;

});
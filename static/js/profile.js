// ================= ACTIVE SIDEBAR =================

document
    .querySelectorAll('.sidebar a[data-page]')
    .forEach(a => {

        if (a.dataset.page === 'profile') {
            a.classList.add('active');
        }

    });


// ================= LOAD EXISTING DATA =================

window.addEventListener("DOMContentLoaded", () => {

    const savedName =
        localStorage.getItem("userName");

    const savedPhoto =
        localStorage.getItem("userPhoto");

    const savedRole =
        localStorage.getItem("userRole") ||
        "Administrator";


    // NAME

    if (savedName) {

        document.getElementById("nameInput").value =
            savedName;

        document.getElementById("profileNameDisplay").innerText =
            savedName;

        document.getElementById("topUserName").innerText =
            savedName;
    }


    // PHOTO

    if (savedPhoto) {

        document.getElementById("previewPhoto").src =
            savedPhoto;

        document.getElementById("topUserPhoto").src =
            savedPhoto;

    }
    else {

        document.getElementById("topUserPhoto").src =
            "https://via.placeholder.com/45";

    }


    // ROLE

    document.getElementById("roleInput").value =
        savedRole;

    document.getElementById("profileRoleDisplay").innerText =
        savedRole;

    document.getElementById("topUserRole").innerText =
        savedRole;

});


// ================= PHOTO PREVIEW =================

document
    .getElementById("photoInput")
    .addEventListener("change", function(e) {

        const file = e.target.files[0];

        if (!file) {
            return;
        }

        const reader = new FileReader();

        reader.onload = function(event) {

            document
                .getElementById("previewPhoto")
                .src = event.target.result;

        };

        reader.readAsDataURL(file);

    });


// ================= SAVE PROFILE =================

function saveProfile() {

    const name =
        document
            .getElementById("nameInput")
            .value
            .trim();


    const photoSrc =
        document
            .getElementById("previewPhoto")
            .src;


    const role =
        document
            .getElementById("roleInput")
            .value;


    // NAME

    if (name) {

        localStorage.setItem(
            "userName",
            name
        );

        document
            .getElementById("profileNameDisplay")
            .innerText = name;

        document
            .getElementById("topUserName")
            .innerText = name;
    }


    // PHOTO

    if (
        photoSrc &&
        !photoSrc.includes("via.placeholder.com")
    ) {

        localStorage.setItem(
            "userPhoto",
            photoSrc
        );

        document
            .getElementById("topUserPhoto")
            .src = photoSrc;
    }


    // ROLE

    localStorage.setItem(
        "userRole",
        role
    );

    document
        .getElementById("profileRoleDisplay")
        .innerText = role;

    document
        .getElementById("topUserRole")
        .innerText = role;


    // SUCCESS MESSAGE

    showToast(
        "Profile saved successfully"
    );

}
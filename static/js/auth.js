/* ==========================================================
   SMARTSTOCK AUTH.JS
   Login + Signup + Forgot Password
   ========================================================== */


/* ================= PASSWORD SHOW / HIDE ================= */

function togglePassword(id, element) {

    const input = document.getElementById(id);

    if (!input) return;

    if (input.type === "password") {
        input.type = "text";
    } else {
        input.type = "password";
    }
}


/* ================= PASSWORD HOVER ================= */

function showPasswordHover(id, element) {

    const input = document.getElementById(id);

    if (!input) return;

    input.type = "text";
}


function hidePasswordHover(id, element) {

    const input = document.getElementById(id);

    if (!input) return;

    input.type = "password";
}


/* ================= SIGNUP ================= */

document.addEventListener("DOMContentLoaded", function () {

    const signupForm = document.querySelector(".signup-card form");

    if (!signupForm) return;

    signupForm.addEventListener("submit", function (event) {

        event.preventDefault();

        const fullName =
            document.getElementById("fullName")?.value.trim();

        const email =
            document.getElementById("signupEmail")?.value.trim();

        const password =
            document.getElementById("signupPassword")?.value;

        const confirmPassword =
            document.getElementById("confirmPassword")?.value;

        const photoInput =
            document.getElementById("profilePhoto");


        /* Password Match */

        if (password !== confirmPassword) {

            alert("Passwords do not match!");

            return;
        }


        /* Save User Information */

        localStorage.setItem("userName", fullName);
        localStorage.setItem("userEmail", email);
        localStorage.setItem("userRole", "Administrator");


        /* Save Password */

        localStorage.setItem("userPassword", password);


        /* Save Profile Photo */

        if (
            photoInput &&
            photoInput.files &&
            photoInput.files[0]
        ) {

            const file = photoInput.files[0];

            const reader = new FileReader();

            reader.onload = function (e) {

                localStorage.setItem(
                    "userPhoto",
                    e.target.result
                );

                alert("Account created successfully!");

                window.location.href = "/login/";

            };

            reader.readAsDataURL(file);

        } else {

            alert("Account created successfully!");

            window.location.href = "/login/";

        }

    });

});


/* ================= LOGIN ================= */

document.addEventListener("DOMContentLoaded", function () {

    const loginForm =
        document.querySelector(".login-box form");

    if (!loginForm) return;


    loginForm.addEventListener("submit", function (event) {

        /*
         Django login form ko submit karna hai,
         isliye yahan preventDefault nahi kar rahe.
        */

        const email =
            document.getElementById("email")?.value.trim();

        const password =
            document.getElementById("loginPassword")?.value;


        /* Remember Me */

        const remember =
            document.getElementById("remember")?.checked;


        if (remember) {

            localStorage.setItem(
                "rememberEmail",
                email
            );

        } else {

            localStorage.removeItem(
                "rememberEmail"
            );

        }

    });


    /* Load Remembered Email */

    const savedEmail =
        localStorage.getItem("rememberEmail");

    if (savedEmail) {

        const emailInput =
            document.getElementById("email");

        const rememberInput =
            document.getElementById("remember");

        if (emailInput) {
            emailInput.value = savedEmail;
        }

        if (rememberInput) {
            rememberInput.checked = true;
        }

    }

});


/* ================= FORGOT PASSWORD ================= */

function resetPassword(event) {

    event.preventDefault();


    const email =
        document.getElementById("resetEmail")?.value.trim();

    const newPassword =
        document.getElementById("newPassword")?.value;

    const confirmPassword =
        document.getElementById("confirmPassword")?.value;


    /* Check Password */

    if (newPassword !== confirmPassword) {

        alert("Passwords do not match!");

        return;
    }


    /* Check Registered Email */

    const savedEmail =
        localStorage.getItem("userEmail");


    if (
        savedEmail &&
        email !== savedEmail
    ) {

        alert("Email address is not registered!");

        return;
    }


    /* Save New Password */

    localStorage.setItem(
        "userPassword",
        newPassword
    );


    alert("Password reset successfully!");


    window.location.href = "/login/";

}
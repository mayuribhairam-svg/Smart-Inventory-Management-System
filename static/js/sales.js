/* ==========================================================
   SMARTSTOCK - SALES PAGE JAVASCRIPT
   ========================================================== */


/* ================= ACTIVE SIDEBAR ================= */

document
    .querySelectorAll(".sidebar a[data-page]")
    .forEach(link => {

        if (link.dataset.page === "sales") {
            link.classList.add("active");
        }

    });



/* ================= LOAD USER DATA ================= */

window.addEventListener("DOMContentLoaded", function () {

    const name =
        localStorage.getItem("userName");

    const photo =
        localStorage.getItem("userPhoto");

    const role =
        localStorage.getItem("userRole")
        || "Administrator";


    /* USER NAME */

    if (name) {

        const userName =
            document.getElementById("userName");

        if (userName) {
            userName.innerText = name;
        }

    }


    /* USER PHOTO */

    const userPhoto =
        document.getElementById("userPhoto");

    if (userPhoto) {

        userPhoto.src =
            photo ||
            "https://via.placeholder.com/45";

    }


    /* USER ROLE */

    const userRole =
        document.getElementById("userRole");

    if (userRole) {
        userRole.innerText = role;
    }

});



/* ==========================================================
   SALES SEARCH
   ========================================================== */

const salesSearch =
    document.getElementById("salesSearch");


if (salesSearch) {

    salesSearch.addEventListener("input", function () {

        const search =
            this.value.toLowerCase().trim();


        const rows =
            document.querySelectorAll(
                "#salesTable tbody tr"
            );


        rows.forEach(function (row) {

            const text =
                row.innerText.toLowerCase();


            if (text.includes(search)) {

                row.style.display = "";

            }
            else {

                row.style.display = "none";

            }

        });

    });

}



/* ==========================================================
   SALES PERIOD FILTER
   ========================================================== */

const salesPeriod =
    document.getElementById("salesPeriod");


if (salesPeriod) {

    salesPeriod.addEventListener("change", function () {

        const selectedPeriod =
            this.value;


        console.log(
            "Selected sales period:",
            selectedPeriod + " days"
        );


        /*
            Abhi tumhare HTML mein static sales data hai,
            isliye yahan sirf selection handle ho raha hai.

            Baad mein Django backend connect karne par
            isi value ke according database/CSV se
            sales filter kar sakte hain.
        */


        if (typeof showToast === "function") {

            if (selectedPeriod === "7") {

                showToast(
                    "Showing sales from last 7 days"
                );

            }
            else {

                showToast(
                    "Showing sales from last 30 days"
                );

            }

        }

    });

}



/* ==========================================================
   RECORD SALE BUTTON
   ========================================================== */

function recordSale() {

    if (typeof showToast === "function") {

        showToast(
            "New sale form opened"
        );

    }

}



/* ==========================================================
   SALES TABLE ROW HOVER
   ========================================================== */

const salesRows =
    document.querySelectorAll(
        "#salesTable tbody tr"
    );


salesRows.forEach(function (row) {

    row.addEventListener("click", function () {

        const orderId =
            this.cells[0]?.innerText;

        const product =
            this.cells[1]?.innerText;

        console.log(
            "Selected Order:",
            orderId,
            product
        );

    });

});



/* ==========================================================
   REFRESH SALES DATA
   ========================================================== */

function refreshSales() {

    if (typeof showToast === "function") {

        showToast(
            "Sales data refreshed"
        );

    }

}



/* ==========================================================
   GSAP ANIMATION
   ========================================================== */

function animateSalesPage() {

    if (
        typeof gsap === "undefined"
    ) {
        return;
    }


    /* Topbar */

    gsap.from(".topbar", {

        opacity: 0,
        y: -20,
        duration: 0.6,
        ease: "power2.out"

    });


    /* Statistics cards */

    gsap.from(".stat-card", {

        opacity: 0,
        y: 20,
        duration: 0.6,
        stagger: 0.12,
        delay: 0.2,
        ease: "power2.out"

    });


    /* Sales panel */

    gsap.from(".panel", {

        opacity: 0,
        y: 20,
        duration: 0.6,
        delay: 0.4,
        ease: "power2.out"

    });

}


window.addEventListener(
    "DOMContentLoaded",
    animateSalesPage
);
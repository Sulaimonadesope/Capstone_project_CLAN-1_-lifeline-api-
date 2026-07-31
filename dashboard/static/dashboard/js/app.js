console.log("LifeLink app.js loaded");

/* ==========================================================
   INITIALIZE
========================================================== */

document.addEventListener("DOMContentLoaded", () => {

    const content = document.getElementById("dashboard-content");

    if (!content) return;

});


/* ==========================================================
   LOAD PARTIAL
========================================================== */

async function loadPartial(url) {

    const content = document.getElementById("dashboard-content");

    if (!content) return;

    content.innerHTML = `
        <div class="text-center py-5">
            <div class="spinner-border text-danger"></div>
        </div>
    `;

    try {

        const response = await fetch(url, {
            headers: {
                "X-Requested-With": "XMLHttpRequest"
            }
        });

        if (!response.ok) {
            throw new Error("Request failed");
        }

        const data = await response.json();

        content.innerHTML = data.html;

        // NEW
        if (addToHistory) {
            history.pushState({ url }, "", url);
        }

        if (window.innerWidth < 992) {

            sidebar?.classList.remove("show");
            overlay?.classList.remove("show");

        }

    }

    catch (error) {

        console.error(error);

        content.innerHTML = `
            <div class="alert alert-danger">
                Failed to load section.
            </div>
        `;

    }

}


/* ==========================================================
   RELOAD RESPONDER ALERT TABLE
========================================================== */

async function reloadAlerts() {

    await loadPartial("/dashboard/alerts-partial/");

}


/* ==========================================================
   GENERIC POST
========================================================== */

async function postAction(url, button) {

    button.disabled = true;

    const original = button.innerHTML;

    button.innerHTML =
        '<i class="fa-solid fa-spinner fa-spin"></i>';

    try {

        const response = await fetch(url, {

            method: "POST",

            headers: {

                "X-CSRFToken": getCSRFToken(),

                "X-Requested-With": "XMLHttpRequest"

            }

        });

        const data = await response.json();

        if (data.success) {

            await reloadAlerts();

        }

        else {

            button.disabled = false;

            button.innerHTML = original;

        }

    }


    catch (error) {

        console.error(error);

        button.disabled = false;

        button.innerHTML = original;

    }

}


/* ==========================================================
   GLOBAL CLICK HANDLER
========================================================== */

document.addEventListener("click", async function (e) {

    /*
    ============================
    SIDEBAR PARTIALS
    ============================
    */

    const partialLink = e.target.closest("[data-partial-url]");

    if (partialLink) {

        e.preventDefault();

        document.querySelectorAll("[data-partial-url]")
            .forEach(link => link.classList.remove("active"));

        partialLink.classList.add("active");

        await loadPartial(partialLink.dataset.partialUrl);

        return;

    }


    /*
    ============================
    AJAX PAGINATION
    ============================
    */

    const pageLink = e.target.closest(".ajax-pagination");

    if (pageLink) {

        e.preventDefault();

        await loadPartial(pageLink.href);

        return;

    }


    /*
    ============================
    ACCEPT ALERT
    ============================
    */

    const acceptBtn = e.target.closest(".accept-btn");

    if (acceptBtn) {

        e.preventDefault();

        await postAction(

            acceptBtn.dataset.url,

            acceptBtn

        );

        return;

    }


    /*
    ============================
    RESOLVE ALERT
    ============================
    */

    const resolveBtn = e.target.closest(".resolve-btn");

    if (resolveBtn) {

        e.preventDefault();

        await postAction(

            resolveBtn.dataset.url,

            resolveBtn

        );

        return;

    }


    /*
    ============================
    EN ROUTE
    ============================
    */

    const enrouteBtn = e.target.closest(".enroute-btn");

    if (enrouteBtn) {

        e.preventDefault();

        await postAction(

            enrouteBtn.dataset.url,

            enrouteBtn

        );

        return;

    }

});


/* ==========================================================
   CSRF
========================================================== */

function getCSRFToken() {

    return document.querySelector("[name=csrfmiddlewaretoken]")?.value
        || getCookie("csrftoken");

}

function getCookie(name) {

    let cookieValue = null;

    if (document.cookie && document.cookie !== "") {

        const cookies = document.cookie.split(";");

        for (let cookie of cookies) {

            cookie = cookie.trim();

            if (cookie.startsWith(name + "=")) {

                cookieValue = decodeURIComponent(

                    cookie.substring(name.length + 1)

                );

            }

        }

    }

    return cookieValue;

}

/* ==========================================
   Mobile Sidebar
========================================== */

document.addEventListener("DOMContentLoaded", () => {

    const toggle = document.getElementById("menuToggle");
    const sidebar = document.querySelector(".sidebar");
    const overlay = document.getElementById("sidebarOverlay");

    console.log("Toggle:", toggle);
    console.log("Sidebar:", sidebar);
    console.log("Overlay:", overlay);

    if (!toggle || !sidebar || !overlay) return;

    toggle.addEventListener("click", () => {

        sidebar.classList.toggle("show");
        overlay.classList.toggle("show");

    });

    overlay.addEventListener("click", () => {

        sidebar.classList.remove("show");
        overlay.classList.remove("show");

    });

});

window.addEventListener("popstate", (event) => {

    if (event.state?.url) {
        loadPartial(event.state.url, false);
    }

});
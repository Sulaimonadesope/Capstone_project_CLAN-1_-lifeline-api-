// // document.addEventListener("DOMContentLoaded", () => {
// //     console.log("LifeLink app.js loaded");

// //     const content = document.getElementById("dashboard-content");
// //     const links = document.querySelectorAll("[data-partial-url]");

// //     if (!content) return;

// //     links.forEach(link => {

// //         link.addEventListener("click", async (e) => {

// //             e.preventDefault();

// //             const url = link.dataset.partialUrl;

// //             links.forEach(l => l.classList.remove("active"));
// //             link.classList.add("active");

// //             content.innerHTML = `
// //                 <div class="d-flex justify-content-center py-5">
// //                     <div class="spinner-border text-danger"></div>
// //                 </div>
// //             `;

// //             try {

// //                 const response = await fetch(url, {
// //                     headers: {
// //                         "X-Requested-With": "XMLHttpRequest"
// //                     }
// //                 });

// //                 const data = await response.json();

// //                 content.innerHTML = data.html;

// //             } catch (error) {

// //                 console.error(error);

// //                 content.innerHTML = `
// //                     <div class="alert alert-danger">
// //                         Failed to load section.
// //                     </div>
// //                 `;
// //             }

// //         });

// //     });

// // });

// document.addEventListener("DOMContentLoaded", () => {

//     console.log("LifeLink app.js loaded");

//     const content = document.getElementById("dashboard-content");

//     if (!content) return;

//     loadPartialLinks(content);

// });


// function loadPartialLinks(content) {

//     const links = content.querySelectorAll("[data-partial-url]");

//     links.forEach(link => {

//         link.addEventListener("click", async (e) => {

//             e.preventDefault();

//             links.forEach(l => l.classList.remove("active"));

//             link.classList.add("active");

//             content.innerHTML = `
//                 <div class="d-flex justify-content-center py-5">
//                     <div class="spinner-border text-danger"></div>
//                 </div>
//             `;

//             try {

//                 const response = await fetch(link.dataset.partialUrl, {

//                     headers: {
//                         "X-Requested-With": "XMLHttpRequest"
//                     }

//                 });

//                 const data = await response.json();

//                 content.innerHTML = data.html;

//                 // loadPartialLinks(content);

//             }

//             catch (error) {

//                 console.error(error);

//                 content.innerHTML = `
//                     <div class="alert alert-danger">
//                         Failed to load section.
//                     </div>
//                 `;

//             }

//         });

//     });

// }

// /* ============================================================
//    RELOAD ALERT TABLE
// ============================================================ */

// async function reloadAlerts() {

//     console.log("reloadAlerts() called");

//     const content = document.getElementById("dashboard-content");

//     if (!content) return;

//     try {

//         const response = await fetch("/dashboard/alerts-partial/", {
//             headers: {
//                 "X-Requested-With": "XMLHttpRequest"
//             }
//         });

//         const data = await response.json();

//         content.innerHTML = data.html;

//         // loadPartialLinks(content);

//     } catch (error) {

//         console.error("Reload failed:", error);

//     }

// }


// /* ============================================================
//    GENERIC POST ACTION
// ============================================================ */

// async function postAction(url, button) {

//     button.disabled = true;

//     const oldHTML = button.innerHTML;

//     button.innerHTML =
//         '<i class="fa-solid fa-spinner fa-spin"></i>';

//     try {

//         const response = await fetch(url, {

//             method: "POST",

//             headers: {

//                 "X-CSRFToken": getCSRFToken(),

//                 "X-Requested-With": "XMLHttpRequest"

//             }

//         });

//         const data = await response.json();

//         console.log("Response from server:", data);

//         if (data.success) {
//             console.log("Reloading alerts...");
//             await reloadAlerts();
//         } else {
//             console.log("Server returned success = false");
//         }

//     } catch (error) {

//         console.error(error);

//         button.disabled = false;

//         button.innerHTML = oldHTML;

//     }

// }


// /* ============================================================
//    BUTTON CLICKS
// ============================================================ */

// document.addEventListener("click", function (e) {

//     // ACCEPT
//     const acceptBtn = e.target.closest(".accept-btn");

//     if (acceptBtn) {

//         postAction(
//             acceptBtn.dataset.url,
//             acceptBtn
//         );

//         return;
//     }


//     // RESOLVE
//     const resolveBtn = e.target.closest(".resolve-btn");

//     if (resolveBtn) {

//         postAction(
//             resolveBtn.dataset.url,
//             resolveBtn
//         );

//         return;
//     }


//     // EN ROUTE
//     const enrouteBtn = e.target.closest(".enroute-btn");

//     if (enrouteBtn) {

//         postAction(
//             enrouteBtn.dataset.url,
//             enrouteBtn
//         );

//         return;
//     }

// });


// /* ============================================================
//    CSRF
// ============================================================ */

// function getCSRFToken() {

//     return document.querySelector("[name=csrfmiddlewaretoken]")?.value
//         || getCookie("csrftoken");

// }

// function getCookie(name) {

//     let cookieValue = null;

//     if (document.cookie && document.cookie !== "") {

//         const cookies = document.cookie.split(";");

//         for (let cookie of cookies) {

//             cookie = cookie.trim();

//             if (cookie.substring(0, name.length + 1) === (name + "=")) {

//                 cookieValue = decodeURIComponent(
//                     cookie.substring(name.length + 1)
//                 );

//                 break;
//             }

//         }

//     }

//     return cookieValue;

// }


// /* ============================================================
//    AJAX PAGINATION
// ============================================================ */

// document.addEventListener("click", async function (e) {

//     const pageLink = e.target.closest(".ajax-pagination");

//     if (!pageLink) return;

//     e.preventDefault();

//     const content = document.getElementById("dashboard-content");

//     try {

//         const response = await fetch(pageLink.href, {
//             headers: {
//                 "X-Requested-With": "XMLHttpRequest"
//             }
//         });

//         const data = await response.json();

//         content.innerHTML = data.html;

//         loadPartialLinks(content);

//     } catch (error) {

//         console.error(error);

//     }

// });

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

        const data = await response.json();

        content.innerHTML = data.html;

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
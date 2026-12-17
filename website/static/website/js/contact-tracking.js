/* Measure contact intent without sending link text, phone numbers or messages. */
(function () {
    "use strict";
    if (!["enginkorkmazer.com", "www.enginkorkmazer.com"].includes(window.location.hostname)) return;

    document.addEventListener("appointment:opened", event => track("appointment_open", event.target));
    document.addEventListener("appointment:copied", event => track("phone_copy", event.target));

    document.addEventListener("click", function (event) {
        const link = event.target.closest?.("a[href]");
        if (!link || typeof window.gtag !== "function") return;
        // Opening the contact chooser is not a phone call click.
        if (link.hasAttribute("data-appointment-dialog") &&
            typeof document.getElementById("appointment-dialog")?.showModal === "function") return;

        let url;
        try {
            url = new URL(link.href, window.location.href);
        } catch (_) {
            return;
        }

        let eventName;
        if (url.protocol === "tel:") {
            eventName = "phone_click";
        } else if (["https:", "http:"].includes(url.protocol)) {
            if (["wa.me", "api.whatsapp.com", "web.whatsapp.com"].includes(url.hostname)) {
                eventName = "whatsapp_click";
            } else if (["doktortakvimi.com", "www.doktortakvimi.com"].includes(url.hostname)) {
                eventName = url.hash === "#profile-reviews" ? "reviews_click" : "appointment_click";
            }
        }
        if (eventName) track(eventName, link);
    });

    function track(eventName, link) {
        if (typeof window.gtag !== "function") return;
        const placement = link.closest(".mobile-contact") ? "mobile_bar"
            : link.closest("#appointment-dialog") ? "appointment_dialog"
            : link.closest("header") ? "header"
            : link.closest("footer") ? "footer"
            : link.closest(".article-sidebar") ? "article_sidebar" : "content";

        // Navigation is never delayed or cancelled by analytics.
        try {
            window.gtag("event", eventName, {
                send_to: "G-SL0BWSPJ2X",
                link_placement: placement,
                transport_type: "beacon"
            });
        } catch (_) {
            // A blocked analytics script must not interfere with contact links.
        }
    }
})();

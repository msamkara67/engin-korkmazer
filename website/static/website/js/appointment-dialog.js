(function () {
    "use strict";
    const dialog = document.getElementById("appointment-dialog");
    if (!dialog || typeof dialog.showModal !== "function") return;
    const status = dialog.querySelector(".appointment-copy-status");
    document.addEventListener("click", function (event) {
        const trigger = event.target.closest?.("[data-appointment-dialog]");
        if (!trigger) return;
        event.preventDefault();
        if (dialog.open) return;
        status.textContent = "";
        dialog.showModal();
        trigger.dispatchEvent(new Event("appointment:opened", { bubbles: true }));
    });
    dialog.querySelector(".appointment-dialog-close").addEventListener("click", () => dialog.close());
    dialog.addEventListener("click", function (event) {
        const bounds = dialog.getBoundingClientRect();
        if (event.target === dialog && (event.clientX < bounds.left || event.clientX > bounds.right ||
            event.clientY < bounds.top || event.clientY > bounds.bottom)) dialog.close();
    });
    dialog.querySelector(".appointment-copy").addEventListener("click", async function () {
        try {
            await navigator.clipboard.writeText("0544 912 86 62");
            status.textContent = "Telefon numarası kopyalandı.";
            dialog.dispatchEvent(new Event("appointment:copied", { bubbles: true }));
        } catch (_) {
            status.textContent = "Kopyalama yapılamadı. 0544 912 86 62 numarasını seçerek kopyalayabilirsiniz.";
        }
    });
})();

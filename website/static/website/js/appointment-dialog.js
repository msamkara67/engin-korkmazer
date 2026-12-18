(function () {
    "use strict";
    const dialog = document.getElementById("appointment-dialog");
    if (!dialog || typeof dialog.showModal !== "function") return;
    const english = document.documentElement.lang === "en";
    const arabic = document.documentElement.lang === "ar";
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
            await navigator.clipboard.writeText(dialog.querySelector(".appointment-dialog-number").textContent.trim());
            status.textContent = arabic
                ? "تم نسخ رقم الهاتف."
                : english
                    ? "Phone number copied."
                    : "Telefon numarası kopyalandı.";
            dialog.dispatchEvent(new Event("appointment:copied", { bubbles: true }));
        } catch (_) {
            status.textContent = arabic
                ? "يرجى تحديد رقم الهاتف أعلاه ونسخه يدويًا."
                : english
                    ? "Select the number above and copy it manually."
                    : "Kopyalama yapılamadı. 0544 912 86 62 numarasını seçerek kopyalayabilirsiniz.";
        }
    });
})();

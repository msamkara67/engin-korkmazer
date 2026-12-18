(() => {
    const tools = document.getElementById("library-tools");
    const search = tools.querySelector("input");
    const reset = tools.querySelector(".library-reset");
    const filters = tools.querySelectorAll("[data-group]");
    const groups = document.querySelectorAll(".library-group");
    const arabic = document.documentElement.lang === "ar";

    const normalize = value => {
        const normalized = value.toLocaleLowerCase("tr").replaceAll("ı", "i")
            .normalize("NFD").replace(/[\u0300-\u036f]/g, "");

        if (!arabic) return normalized;

        return normalized
            .replace(/[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed]/g, "")
            .replace(/\u0640/g, "")
            .replace(/[أإآٱ]/g, "ا")
            .replace(/ى/g, "ي");
    };
    let category = "";

    function update() {
        let count = 0;
        const words = normalize(search.value.trim()).split(/\s+/);
        filters.forEach(button => button.setAttribute("aria-pressed", button.dataset.group === category));
        groups.forEach(group => {
            const before = count;
            group.querySelectorAll("li").forEach(item => {
                const text = normalize([group.dataset.category, item.textContent, item.dataset.terms].join(" "));
                item.hidden = (category && category !== group.dataset.category) ||
                    !words.every(word => text.includes(word));
                if (!item.hidden) count++;
            });
            group.hidden = before === count;
        });
        tools.querySelector("[role=status]").textContent = arabic
            ? (count ? "عدد المقالات: " + count : "لم يتم العثور على مقالات مطابقة.")
            : document.documentElement.lang === "en"
                ? (count ? count + (count === 1 ? " article" : " articles") : "No matching articles.")
                : count ? count + " yazı" : "Eşleşen yazı bulunamadı.";
        reset.hidden = count > 0;
    }
    search.addEventListener("input", update);
    filters.forEach(button => button.addEventListener("click", () => {
        category = button.dataset.group;
        update();
    }));
    reset.addEventListener("click", () => {
        category = search.value = "";
        update();
        search.focus();
    });
    update();
    tools.hidden = false;
})();

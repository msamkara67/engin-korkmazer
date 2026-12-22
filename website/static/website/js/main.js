document.addEventListener("DOMContentLoaded", function () {

    if (!document.getElementById("main-video")) return;

    const videos = [
        {
            id: "Wdqhq9UZ5QM",
            category: "JİNEKOLOJİK ONKOLOJİ",
            title: "Eylül 2026 — Jinekolojik Kanserler Farkındalık Ayı"
        },

        {
            id: "cbzwvtSGDRo",
            category: "VİDEOLAR",
            title: "Kadın Kanserleri Hakkında"
        },

        {
            id: "ActFl2yGE38",
            thumbnail: "sddefault",
            category: "JİNEKOLOJİ",
            title: "Çikolata Kisti ve Kapalı Ameliyat"
        },

        {
            id: "AS64zxLgn40",
            category: "LAPAROSKOPİK CERRAHİ",
            title: "Laparoskopik cerrahi uygulamaları"
        },

        {
            id: "b0lQO8aWqHU",
            category: "KADIN SAĞLIĞI",
            title: "Kadın sağlığında güncel yaklaşımlar"
        },

        {
            id: "7Yti_V0w7M4",
            thumbnail: "sddefault",
            category: "JİNEKOLOJİ",
            title: "Jinekolojik hastalıklarda değerlendirme"
        },

        {
            id: "1kChxDgmKq8",
            thumbnail: "sddefault",
            category: "GEBELİK",
            title: "Gebelik sürecinde dikkat edilmesi gerekenler"
        },

        {
            id: "cbcEbTRG-L8",
            category: "KADIN SAĞLIĞI",
            title: "Kadın sağlığı üzerine kısa bilgiler"
        },

        {
            id: "OwDbCuONzAQ",
            category: "JİNEKOLOJİ",
            title: "Jinekolojik değerlendirme ve tedavi"
        },

        {
            id: "QzGgZeii0C4",
            thumbnail: "sddefault",
            category: "GEBELİK",
            title: "Gebelik ve doğum süreci"
        },

        {
            id: "tUhGeE_vPz8",
            thumbnail: "sddefault",
            category: "CERRAHİ",
            title: "Cerrahi tedavi seçenekleri"
        },

        {
            id: "B8PWCgdCA4E",
            category: "DOKTOR ANLATIYOR",
            title: "Doç. Dr. Engin Korkmazer anlatıyor"
        }

    ];


    // Rotate once per Turkish calendar day, identically for every visitor.
    if (document.documentElement.lang === "en") {
        const labels = [
            ["Gynecologic Oncology", "September 2026 — Gynecologic Cancer Awareness Month"],
            ["Videos", "Understanding Gynecologic Cancers"],
            ["Gynecology", "Ovarian Endometriomas and Laparoscopy"],
            ["Laparoscopic Surgery", "Applications of Laparoscopic Surgery"],
            ["Women’s Health", "Current Approaches to Women’s Health"],
            ["Gynecology", "Assessing Gynecologic Conditions"],
            ["Pregnancy", "What to Keep in Mind During Pregnancy"],
            ["Women’s Health", "Women’s Health in Brief"],
            ["Gynecology", "Gynecologic Assessment and Treatment"],
            ["Pregnancy", "Pregnancy and Childbirth"],
            ["Surgery", "Surgical Treatment Options"],
            ["The Doctor Explains", "Dr. Engin Korkmazer Explains"]
        ];
        videos.forEach((video, i) => {
            if (labels[i]) [video.category, video.title] = labels[i];
        });
    }

    if (document.documentElement.lang === "ar") {
        const labels = [
            ["أورام الجهاز التناسلي الأنثوي", "سبتمبر 2026 — شهر التوعية بسرطانات الجهاز التناسلي الأنثوي"],
            ["مقاطع الفيديو", "التعرف على سرطانات الجهاز التناسلي الأنثوي"],
            ["أمراض النساء", "أكياس الشوكولاتة في المبيض وجراحة المناظير"],
            ["جراحة المناظير", "تطبيقات جراحة المناظير"],
            ["صحة المرأة", "الأساليب الحديثة في صحة المرأة"],
            ["أمراض النساء", "تقييم أمراض النساء"],
            ["الحمل", "ما ينبغي مراعاته أثناء الحمل"],
            ["صحة المرأة", "معلومات موجزة حول صحة المرأة"],
            ["أمراض النساء", "التقييم والعلاج في أمراض النساء"],
            ["الحمل", "الحمل والولادة"],
            ["الجراحة", "خيارات العلاج الجراحي"],
            ["الطبيب يشرح", "الأستاذ المشارك الدكتور إنجين كوركمازر يشرح"]
        ];

        videos.forEach((video, i) => {
            if (labels[i]) [video.category, video.title] = labels[i];
        });
    }

    // Each video gets a turn in the main player before the cycle repeats.
    const dateParts = new Intl.DateTimeFormat("en-US", {
        timeZone: "Europe/Istanbul",
        year: "numeric",
        month: "numeric",
        day: "numeric"
    }).formatToParts(new Date());
    const calendarDate = Object.fromEntries(
        dateParts.map(part => [part.type, part.value])
    );
    const dayNumber = Math.floor(Date.UTC(
        Number(calendarDate.year),
        Number(calendarDate.month) - 1,
        Number(calendarDate.day)
    ) / 86400000);
    const dailyOffset = dayNumber % videos.length;
    videos.push(...videos.splice(0, dailyOffset));

    const groupSize = 4;

    let currentGroup = 0;

    let activeVideo = videos[0];


    const mainVideo =
        document.getElementById("main-video");

    const videoSide =
        document.querySelector(".video-side");

    const prevButton =
        document.getElementById("video-prev-group");

    const nextButton =
        document.getElementById("video-next-group");

    const groupNumber =
        document.getElementById("video-group-number");


    const totalGroups =
        Math.ceil(
            videos.length /
            groupSize
        );


    function loadCover(image, video) {
        const sizes = video.thumbnail === "sddefault"
            ? ["sddefault", "hqdefault"]
            : ["maxresdefault", "sddefault", "hqdefault"];
        function nextSize() {
            const size = sizes.shift();
            image.onerror = sizes.length ? nextSize : null;
            image.onload = sizes.length ? () => {
                // YouTube sometimes returns a tiny placeholder for missing covers.
                if (image.naturalWidth < 480) nextSize();
            } : null;
            image.src = `https://img.youtube.com/vi/${video.id}/${size}.jpg`;
        }
        nextSize();
    }

    function showMainVideo(video) {

        activeVideo = video;

        mainVideo.dataset.videoId =
            video.id;

        mainVideo.innerHTML = `
            <button
                class="main-video-cover"
                type="button"
            >

                <img
                    decoding="async"
                    alt="Doç. Dr. Engin Korkmazer video"
                >

                <span class="video-play-button">
                    ▶
                </span>

                <div class="video-overlay">

                    <span>
                        ${video.category}
                    </span>

                    <strong>
                        ${video.title}
                    </strong>

                </div>

            </button>
        `;


        const cover =
            mainVideo.querySelector(
                ".main-video-cover"
            );


        loadCover(cover.querySelector("img"), video);
        cover.addEventListener(
            "click",
            function () {

                playMainVideo(
                    video.id
                );

            }
        );


        updateActiveCard();
    }


    function playMainVideo(videoId) {

        mainVideo.innerHTML = `
            <iframe
                src="https://www.youtube.com/embed/${videoId}?autoplay=1&rel=0"
                title="Doç. Dr. Engin Korkmazer"
                referrerpolicy="strict-origin-when-cross-origin"
                allow="
                    accelerometer;
                    autoplay;
                    clipboard-write;
                    encrypted-media;
                    gyroscope;
                    picture-in-picture;
                    web-share
                "
                allowfullscreen>
            </iframe>
        `;

    }


    function renderSideVideos() {

        const start =
            currentGroup *
            groupSize;

        const end =
            start +
            groupSize;

        const groupVideos =
            videos.slice(
                start,
                end
            );


        videoSide.innerHTML = "";


        groupVideos.forEach(
            function (video) {

                const button =
                    document.createElement(
                        "button"
                    );


                button.type =
                    "button";


                button.className =
                    "side-video-card";


                button.dataset.videoId =
                    video.id;


                button.innerHTML = `

                    <img
                        decoding="async"
                        alt=""
                    >

                    <div
                        class="side-video-content"
                    >

                        <span>
                            ${video.category}
                        </span>

                        <strong>
                            ${video.title}
                        </strong>

                    </div>
                `;


                loadCover(button.querySelector("img"), video);
                button.addEventListener(
                    "click",
                    function () {

                        showMainVideo(
                            video
                        );

                    }
                );


                videoSide.appendChild(
                    button
                );

            }
        );


        groupNumber.textContent =
            `${currentGroup + 1} / ${totalGroups}`;


        updateActiveCard();
    }


    function updateActiveCard() {

        const cards =
            document.querySelectorAll(
                ".side-video-card"
            );


        cards.forEach(
            function (card) {

                if (
                    card.dataset.videoId ===
                    activeVideo.id
                ) {

                    card.classList.add(
                        "active"
                    );

                }

                else {

                    card.classList.remove(
                        "active"
                    );

                }

            }
        );

    }


    prevButton.addEventListener(
        "click",
        function () {

            currentGroup--;

            if (
                currentGroup < 0
            ) {

                currentGroup =
                    totalGroups - 1;

            }

            renderSideVideos();

        }
    );


    nextButton.addEventListener(
        "click",
        function () {

            currentGroup++;

            if (
                currentGroup >=
                totalGroups
            ) {

                currentGroup = 0;

            }

            renderSideVideos();

        }
    );


    showMainVideo(
        activeVideo
    );

    renderSideVideos();

});

/* ==========================================================
   HERO SLIDER
========================================================== */

document.addEventListener("DOMContentLoaded", function () {

    const slides = document.querySelectorAll(".hero-slide");
    const dots = document.querySelectorAll(".hero-dot");

    if (!slides.length || !dots.length) return;

    let currentSlide = 0;
    let sliderInterval;

    function showSlide(index) {

        slides.forEach((slide, i) => {

            slide.classList.remove("active", "leaving");

            if (i === currentSlide && i !== index) {
                slide.classList.add("leaving");
            }

        });

        dots.forEach((dot) => {
            dot.classList.remove("active");
        });

        slides[index].classList.add("active");
        dots[index].classList.add("active");

        currentSlide = index;
    }

    function nextSlide() {
        const next = (currentSlide + 1) % slides.length;
        showSlide(next);
    }

    function startSlider() {
        sliderInterval = setInterval(nextSlide, 7000);
    }

    function resetSlider() {
        clearInterval(sliderInterval);
        startSlider();
    }

    dots.forEach((dot) => {

        dot.addEventListener("click", function () {

            const index = parseInt(this.dataset.slide);

            showSlide(index);
            resetSlider();

        });

    });

    /* TOUCH / SWIPE CONTROL */

    let touchStartX = 0;
    let touchStartY = 0;

    const slider = document.querySelector(".hero-slider");

    if (slider) {

        slider.addEventListener("touchstart", function (event) {

            touchStartX = event.changedTouches[0].screenX;
            touchStartY = event.changedTouches[0].screenY;

        }, { passive: true });


        slider.addEventListener("touchend", function (event) {

            const touchEndX = event.changedTouches[0].screenX;
            const touchEndY = event.changedTouches[0].screenY;

            const diffX = touchStartX - touchEndX;
            const diffY = touchStartY - touchEndY;

            /* Vertical movement is greater:
            user is scrolling the page, do nothing */
            if (Math.abs(diffY) > Math.abs(diffX)) {
                return;
            }

            /* Ignore very small finger movements */
            if (Math.abs(diffX) < 50) {
                return;
            }


            /* Swipe left -> next slide */
            if (diffX > 0) {

                const next = (currentSlide + 1) % slides.length;

                showSlide(next);
                resetSlider();

            }

            /* Swipe right -> previous slide */
            else {

                const previous =
                    (currentSlide - 1 + slides.length) % slides.length;

                showSlide(previous);
                resetSlider();

            }

        }, { passive: true });

    }

    startSlider();

});

/* ==========================================================
   MOBILE HEADER / HAMBURGER MENU
========================================================== */

document.addEventListener("DOMContentLoaded", function () {

    const header = document.querySelector(".site-header");
    const menuToggle = document.querySelector(".mobile-menu-toggle");
    if (!header || !menuToggle) return;
    const menus = header.querySelectorAll(".health-topics, .language-dropdown");

    function closeOthers(target) {
        menus.forEach(menu => {
            if (!menu.contains(target)) menu.open = false;
        });
    }

    function closeMenu() {
        closeOthers(null);
        header.classList.remove("menu-open");
        menuToggle.setAttribute("aria-expanded", "false");
    }

    menuToggle.addEventListener("click", () => {
        const open = header.classList.toggle("menu-open");
        menuToggle.setAttribute("aria-expanded", String(open));
        closeOthers(null);
    });

    document.addEventListener("click", event => {
        if (!header.contains(event.target) || event.target.closest(".main-nav a")) closeMenu();
        else closeOthers(event.target);
    });

    document.addEventListener("focusin", event => {
        if (!header.contains(event.target)) closeMenu();
        else closeOthers(event.target);
    });

    document.addEventListener("keydown", event => {
        if (event.key !== "Escape") return;
        const openMenu = header.querySelector("details[open]");
        if (openMenu) {
            openMenu.open = false;
            openMenu.querySelector("summary").focus();
        } else if (header.classList.contains("menu-open")) {
            closeMenu();
            menuToggle.focus();
        }
    });

    window.matchMedia("(max-width: 900px)").addEventListener("change", closeMenu);
});

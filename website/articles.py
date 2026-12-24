# Category, URL name, display title and additional search terms.
ARTICLE_GROUPS = (
    ("Jinekoloji", (
        ("website:hpv", "HPV Enfeksiyonu ve Yüksek Riskli HPV Tipleri", ""),
        ("website:genital_warts", "Genital Siğil ve HPV", ""),
        ("website:hpv_vaccine", "HPV Aşısı ve Doz Takvimi", ""),
        ("website:colposcopy", "Kolposkopi ve Rahim Ağzı Biyopsisi", ""),
        ("website:intrauterine_device", "Spiral Çeşitleri ve Kullanımı", "rahim içi araç"),
        ("website:nexplanon", "Nexplanon Cilt Altı Doğum Kontrol İmplantı", ""),
        ("website:abortion", "Kürtaj Yöntemleri ve İşlem Sonrası", ""),
        ("website:hysteroscopy", "Histeroskopi ile Tanı ve Tedavi", ""),
        ("website:asherman_syndrome", "Rahim İçi Yapışıklık (Asherman Sendromu)", ""),
        ("website:uterine_septum", "Rahim Perdesi (Uterin Septum)", ""),
        ("website:fibroids", "Miyom Belirtileri ve Tedavisi", "myom"),
        ("website:laparoscopic_myomectomy", "Rahim Koruyucu Kapalı Miyom Ameliyatı", "miyomektomi"),
        ("website:vaginal_agenesis", "Vajinal Agenezi ve MRKH Sendromu", ""),
        ("website:laparoscopic_neovagina", "Laparoskopik Neovajina Cerrahisi", ""),
        ("website:endometriosis", "Endometriozis ve Çikolata Kisti Tedavisi", "endometriosis"),
        ("website:ectopic_pregnancy", "Dış Gebelik Belirtileri ve Tedavisi", ""),
        ("website:isthmocele", "İstmosel (Sezaryen Skar Defekti)", "sezaryen skar defekti"),
        ("website:pcos", "Polikistik Over Sendromu (PKOS)", "polikistik over sendromu"),
        ("website:hsg", "Rahim Filmi (HSG) Nasıl Çekilir?", ""),
        ("website:tubal_reanastomosis", "Tüp Açma Ameliyatı (Tubal Reanastomoz)", "tüplerin açılması, tüp bağlama geri alma"),
        ("website:ovarian_cysts", "Yumurtalık Kistleri ve Tedavi Seçenekleri", ""),
        ("website:laparoscopic_hysterectomy", "Kapalı Rahim Alma Ameliyatı (Histerektomi)", "histerektomi"),
        ("website:advanced_laparoscopic_surgery", "İleri Laparoskopik Cerrahi", ""),
    )),
    ("Onkoloji", (
        ("website:gynecologic_oncology", "Jinekolojik Onkoloji ve Kanser Cerrahisi", ""),
        ("website:brca", "BRCA1 ve BRCA2 Gen Mutasyonları", ""),
        ("website:cervical_cancer", "Rahim Ağzı Kanseri Belirtileri ve Tedavisi", ""),
        ("website:trachelectomy", "Rahim Ağzı Kanserinde Trakelektomi", ""),
        ("website:smear_hpv_test", "Smear ve HPV Testi", ""),
        ("website:endometrium_cancer", "Rahim Kanseri (Endometrium Kanseri)", ""),
        ("website:endometrial_hyperplasia", "Rahim Duvarı Kalınlaşması (Endometrial Hiperplazi)", ""),
        ("website:endometrial_biopsy", "Endometrial Biyopsi (Rahimden Parça Alınması)", ""),
        ("website:ovarian_cancer", "Yumurtalık Kanseri Belirtileri ve Tedavisi", ""),
        ("website:ovarian_fertility_sparing_surgery", "Yumurtalık Kanserinde Doğurganlığı Koruma", ""),
        ("website:vulvar_cancer", "Vulva Kanseri Belirtileri ve Tedavisi", ""),
        ("website:cin", "CIN 1, CIN 2 ve CIN 3 Nedir?", ""),
        ("website:leep_conization", "LEEP ve Konizasyon", ""),
    )),
    ("Yüksek Riskli Gebelik", (
        ("website:high_risk_pregnancy", "Yüksek Riskli Gebelik Takibi", "hamilelik"),
        ("website:cerclage", "Serklaj (Rahim Ağzı Dikişi)", "servikal yetmezlik"),
        ("website:abdominal_cerclage", "Laparoskopik Abdominal Serklaj", "kapalı yöntemle rahim ağzı dikişi"),
        ("website:amniocentesis", "Amniyosentez Nasıl Yapılır?", ""),
        ("website:cvs", "CVS (Plasenta Biyopsisi)", ""),
        ("website:cesarean_scar_pregnancy", "Sezaryen Skar Gebeliği", ""),
    )),
    ("Plasental Yapışıklıklar", (
        ("website:placenta_percreta", "Plasenta Previa ve Plasenta Perkreata", "yapışık plasenta"),
        ("website:placenta_preserving_surgery", "Yapışık Plasentada Rahim Koruyucu Cerrahi", ""),
    )),
    ("Ürojinekoloji", (
        ("website:urogynecology", "Ürojinekoloji ve Pelvik Taban Sorunları", ""),
        ("website:urinary_incontinence", "Kadınlarda İdrar Kaçırma ve Tedavisi", ""),
        ("website:overactive_bladder", "Aşırı Aktif Mesane Belirtileri ve Tedavisi", ""),
        ("website:uterine_prolapse", "Rahim Sarkması Belirtileri ve Tedavisi", "uterin prolapsus"),
        ("website:laparoscopic_sacrocolpopexy", "Laparoskopik Sakrokolpopeksi", ""),
    )),
)


def navigation(request):
    from .language import localize_text
    groups = [
        (localize_text(group), [(name, localize_text(title), terms) for name, title, terms in articles])
        for group, articles in ARTICLE_GROUPS
    ]
    language = getattr(request, "LANGUAGE_CODE", "tr")
    path = request.path[3:] if language in ("en", "ar") else request.path

    menu_order = ("Onkoloji", "Jinekoloji", "Plasental Yapışıklıklar", "Ürojinekoloji", "Yüksek Riskli Gebelik")
    by_category = dict(zip((category for category, _ in ARTICLE_GROUPS), groups))
    return {
        "menu_groups": [by_category[category] for category in menu_order],
        "navigation_groups": groups,
        "english": language == "en",
        "arabic": language == "ar",
        "site_language": language,
        "tr_path": path,
        "en_path": "/en" + path,
        "ar_path": "/ar" + path,
    }

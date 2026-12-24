from django.urls import path
from . import views

app_name = "website"

urlpatterns = [
    path("kvkk-aydinlatma-metni/", views.callback_privacy, name="callback_privacy"),
    path("callback/submit/", views.callback_submit, name="callback_submit"),
    path("endometrial-biyopsi/", views.endometrial_biopsy, name="endometrial_biopsy"),
    path("brca-gen-mutasyonu/", views.brca, name="brca"),
    path("histerosalpingografi-hsg-rahim-filmi/", views.hsg, name="hsg"),
    path("polikistik-over-sendromu/", views.pcos, name="pcos"),
    path("endometrial-hiperplazi-rahim-duvari-kalinlasmasi/", views.endometrial_hyperplasia, name="endometrial_hyperplasia"),
    path("yumurtalik-kanserinde-dogurganlik-koruyucu-cerrahi/", views.ovarian_fertility_sparing_surgery, name="ovarian_fertility_sparing_surgery"),
    path("trakelektomi-ameliyati/", views.trachelectomy, name="trachelectomy"),
    path("nexplanon-cilt-alti-implanti/", views.nexplanon, name="nexplanon"),
    path("kurtaj/", views.abortion, name="abortion"),
    path("dis-gebelik/", views.ectopic_pregnancy, name="ectopic_pregnancy"),
    path("istmosel-sezaryen-skar-defekti/", views.isthmocele, name="isthmocele"),
    path("serklaj-rahim-agzi-dikisi/", views.cerclage, name="cerclage"),
    path("laparoskopik-abdominal-serklaj/", views.abdominal_cerclage, name="abdominal_cerclage"),
    path("amniyosentez/", views.amniocentesis, name="amniocentesis"),
    path("cvs-plasenta-biyopsisi/", views.cvs, name="cvs"),
    path("sezaryen-skar-gebeligi/", views.cesarean_scar_pregnancy, name="cesarean_scar_pregnancy"),
    path("asiri-aktif-mesane/", views.overactive_bladder, name="overactive_bladder"),
    path("genital-sigil/", views.genital_warts, name="genital_warts"),
    path("uterin-septum-rahim-perdesi/", views.uterine_septum, name="uterine_septum"),
    path("rahimde-yapisiklik-asherman-sendromu/", views.asherman_syndrome, name="asherman_syndrome"),
    path("smear-ve-hpv-testi/", views.smear_hpv_test, name="smear_hpv_test"),
    path("laparoskopik-sakrokolpopeksi/", views.laparoscopic_sacrocolpopexy, name="laparoscopic_sacrocolpopexy"),
    path("laparoskopik-neovajina-cerrahisi/", views.laparoscopic_neovagina, name="laparoscopic_neovagina"),
    path("plasenta-perkreata-rahim-koruyucu-cerrahi/", views.placenta_preserving_surgery, name="placenta_preserving_surgery"),
    path("spiral/", views.intrauterine_device, name="intrauterine_device"),
    path("vulva-kanseri/", views.vulvar_cancer, name="vulvar_cancer"),
    path("rahim-koruyucu-laparoskopik-miyom-cerrahisi/", views.laparoscopic_myomectomy, name="laparoscopic_myomectomy"),
    path("histeroskopi/", views.hysteroscopy, name="hysteroscopy"),
    path("tup-acma-ameliyati-tubal-reanastomoz/", views.tubal_reanastomosis, name="tubal_reanastomosis"),
    path("robots.txt", views.robots_txt, name="robots_txt"),
    path("", views.home, name="home"),
    path("hakkimda/", views.about, name="about"),
    path("uzmanlik-alanlari/", views.expertise, name="expertise"),
    path("hasta-bilgilendirme/", views.patient_info, name="patient_info"),
    path("iletisim/", views.contact, name="contact"),
    path("endometriozis/", views.endometriosis, name="endometriosis"),
    path("hpv/", views.hpv, name="hpv"),
    path("hpv-asisi/", views.hpv_vaccine, name="hpv_vaccine"),
    path("kolposkopi/", views.colposcopy, name="colposcopy"),
    path("cin/", views.cin, name="cin"),
    path("vajinal-agenezi/", views.vaginal_agenesis, name="vaginal_agenesis"),
    path(
        "laparoskopik-histerektomi/",
        views.laparoscopic_hysterectomy,
        name="laparoscopic_hysterectomy"
    ),
    path("miyomlar/", views.fibroids, name="fibroids"),
        path(
        "idrar-kacirma/",
        views.urinary_incontinence,
        name="urinary_incontinence"
    ),

    path(
        "riskli-gebelik/",
        views.high_risk_pregnancy,
        name="high_risk_pregnancy"
    ),

    path(
        "yumurtalik-kistleri/",
        views.ovarian_cysts,
        name="ovarian_cysts"
    ),

    path(
        "ileri-laparoskopik-cerrahi/",
        views.advanced_laparoscopic_surgery,
        name="advanced_laparoscopic_surgery"
    ),

    path(
        "jinekolojik-onkoloji/",
        views.gynecologic_oncology,
        name="gynecologic_oncology"
    ),

    path(
        "urojinekoloji/",
        views.urogynecology,
        name="urogynecology"
    ),

    path(
        "rahim-sarkmasi/",
        views.uterine_prolapse,
        name="uterine_prolapse"
    ),

    path(
        "rahim-agzi-kanseri/",
        views.cervical_cancer,
        name="cervical_cancer"
    ),

    path(
        "yumurtalik-kanseri/",
        views.ovarian_cancer,
        name="ovarian_cancer"
    ),

    path(
        "plasenta-previa-percreta/",
        views.placenta_percreta,
        name="placenta_percreta"
    ),

    path("leep-konizasyon/", views.leep_conization, name="leep_conization"),

    path(
        "rahim-endometrium-kanseri/",
        views.endometrium_cancer,
        name="endometrium_cancer",
    ),

    
]

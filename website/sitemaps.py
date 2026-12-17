from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class StaticViewSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.8

    protocol = "https"

    def get_domain(self, site=None):
        return "enginkorkmazer.com"

    def items(self):
        return [
            "website:home",
            "website:about",
            "website:expertise",
            "website:patient_info",
            "website:contact",

            "website:endometriosis",
            "website:hpv",
            "website:genital_warts",
            "website:hpv_vaccine",
            "website:intrauterine_device",
            "website:nexplanon",
            "website:abortion",
            "website:ectopic_pregnancy",
            "website:isthmocele",
            "website:hsg",
            "website:pcos",
            "website:colposcopy",
            "website:hysteroscopy",
            "website:asherman_syndrome",
            "website:uterine_septum",
            "website:vaginal_agenesis",
            "website:laparoscopic_neovagina",
            "website:fibroids",
            "website:laparoscopic_myomectomy",

            "website:laparoscopic_hysterectomy",
            "website:advanced_laparoscopic_surgery",

            "website:ovarian_cysts",

            "website:gynecologic_oncology",
            "website:brca",
            "website:cervical_cancer",
            "website:trachelectomy",
            "website:smear_hpv_test",
            "website:cin",
            "website:leep_conization",
            "website:endometrium_cancer",
            "website:ovarian_cancer",
            "website:endometrial_hyperplasia",
            "website:endometrial_biopsy",
            "website:ovarian_fertility_sparing_surgery",
            "website:vulvar_cancer",

            "website:urogynecology",
            "website:urinary_incontinence",
            "website:overactive_bladder",
            "website:uterine_prolapse",
            "website:laparoscopic_sacrocolpopexy",

            "website:placenta_percreta",
            "website:placenta_preserving_surgery",

            "website:high_risk_pregnancy",
            "website:cerclage",
            "website:abdominal_cerclage",
            "website:amniocentesis",
            "website:cvs",
            "website:cesarean_scar_pregnancy",
        ]

    def location(self, item):
        return reverse(item)

    def priority(self, item):
        if item == "website:home":
            return 1.0
        return 0.8

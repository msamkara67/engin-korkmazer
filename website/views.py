from django.shortcuts import render

def endometrial_biopsy(request):
    return render(request, "website/endometrial_biopsy.html")


def brca(request):
    return render(request, "website/brca.html")

from django.http import HttpResponse


def home(request):
    return render(request, "website/home.html")


def about(request):
    return render(request, "website/about.html")

def expertise(request):
    return render(request, "website/expertise.html")

def patient_info(request):
    return render(request, "website/patient_info.html")

def contact(request):
    return render(request, "website/contact.html")

def endometriosis(request):
    return render(request, "website/endometriosis.html")

def laparoscopic_hysterectomy(request):
    return render(request, "website/laparoscopic_hysterectomy.html")

def fibroids(request):
    return render(request, "website/fibroids.html")

def urinary_incontinence(request):
    return render(request, "website/urinary_incontinence.html")

def overactive_bladder(request):
    return render(request, "website/overactive_bladder.html")

def abortion(request):
    return render(request, "website/abortion.html")

def ectopic_pregnancy(request):
    return render(request, "website/ectopic_pregnancy.html")

def isthmocele(request):
    return render(request, "website/isthmocele.html")

def nexplanon(request):
    return render(request, "website/nexplanon.html")

def trachelectomy(request):
    return render(request, "website/trachelectomy.html")

def ovarian_fertility_sparing_surgery(request):
    return render(request, "website/ovarian_fertility_sparing_surgery.html")

def endometrial_hyperplasia(request):
    return render(request, "website/endometrial_hyperplasia.html")

def high_risk_pregnancy(request):
    return render(request, "website/high_risk_pregnancy.html")

def cerclage(request):
    return render(request, "website/cerclage.html")


def abdominal_cerclage(request):
    return render(request, "website/abdominal_cerclage.html")


def amniocentesis(request):
    return render(request, "website/amniocentesis.html")

def cvs(request):
    return render(request, "website/cvs.html")

def cesarean_scar_pregnancy(request):
    return render(request, "website/cesarean_scar_pregnancy.html")

def ovarian_cysts(request):
    return render(request, "website/ovarian_cysts.html")

def advanced_laparoscopic_surgery(request):
    return render(request, "website/advanced_laparoscopic_surgery.html")

def gynecologic_oncology(request):
    return render(request, "website/gynecologic_oncology.html")

def urogynecology(request):
    return render(request, "website/urogynecology.html")

def robots_txt(request):
    content = """User-agent: *
Allow: /
Disallow: /admin/

Sitemap: {scheme}://{host}/sitemap.xml
""".format(
        scheme=request.scheme,
        host=request.get_host()
    )

    return HttpResponse(content, content_type="text/plain")

def hpv(request):
    return render(request, "website/hpv.html")

def uterine_prolapse(request):
    return render(request, "website/uterine_prolapse.html")

def cervical_cancer(request):
    return render(request, "website/cervical_cancer.html")

def ovarian_cancer(request):
    return render(request, "website/ovarian_cancer.html")

def placenta_percreta(request):
    return render(request, "website/placenta_percreta.html")

def leep_conization(request):
    return render(request, "website/leep_conization.html")

def endometrium_cancer(request):
    return render(request, "website/endometrium_cancer.html")

def colposcopy(request):
    return render(request, "website/colposcopy.html")


def cin(request):
    return render(request, "website/cin.html")


def vaginal_agenesis(request):
    return render(request, "website/vaginal_agenesis.html")


def hysteroscopy(request):
    return render(request, "website/hysteroscopy.html")


def hpv_vaccine(request):
    return render(request, "website/hpv_vaccine.html")


def laparoscopic_myomectomy(request):
    return render(request, "website/laparoscopic_myomectomy.html")


def vulvar_cancer(request):
    return render(request, "website/vulvar_cancer.html")


def intrauterine_device(request):
    return render(request, "website/intrauterine_device.html")


def placenta_preserving_surgery(request):
    return render(request, "website/placenta_preserving_surgery.html")


def laparoscopic_neovagina(request):
    return render(request, "website/laparoscopic_neovagina.html")


def laparoscopic_sacrocolpopexy(request):
    return render(request, "website/laparoscopic_sacrocolpopexy.html")


def smear_hpv_test(request):
    return render(request, "website/smear_hpv_test.html")


def asherman_syndrome(request):
    return render(request, "website/asherman_syndrome.html")


def uterine_septum(request):
    return render(request, "website/uterine_septum.html")


def genital_warts(request):
    return render(request, "website/genital_warts.html")


def pcos(request):
    return render(request, "website/pcos.html")


def hsg(request):
    return render(request, "website/hsg.html")

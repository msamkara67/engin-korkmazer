from django.shortcuts import render
from django.conf import settings
from django.http import Http404


def endometrial_biopsy(request):
    return render(request, "website/endometrial_biopsy.html")


def brca(request):
    return render(request, "website/brca.html")

from django.http import HttpResponse


def home(request):
    return render(
        request,
        "website/home.html",
        {
            "callback_enabled": settings.CALLBACK_ENABLED,
            "callback_success":
                request.GET.get("callback") == "success",
        },
    )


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

Sitemap: https://enginkorkmazer.com/sitemap.xml
"""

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


def tubal_reanastomosis(request):
    return render(request, "website/tubal_reanastomosis.html")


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

# CALLBACK REQUEST
import re
from datetime import timedelta

from django.http import HttpResponseRedirect, HttpResponseBadRequest
from django.utils import timezone
from django.views.decorators.http import require_POST

from .models import CallbackRequest
from .callback_rate_limit import callback_rate_allowed
from .callback_retention import purge_expired_callback_requests


@require_POST
def callback_submit(request):

    if not settings.CALLBACK_ENABLED:
        raise Http404()


    if not callback_rate_allowed(request):
        language = getattr(
            request, "LANGUAGE_CODE", "tr"
        ).lower().split("-")[0]

        messages = {
            "en": "Too many requests. Please try again later.",
            "ar": "لقد أرسلت عددًا كبيرًا من الطلبات. يرجى المحاولة مرة أخرى لاحقًا.",
            "tr": "Cok fazla istek gonderdiniz. Lutfen daha sonra tekrar deneyiniz.",
        }

        message = messages.get(language, messages["tr"])

        response = HttpResponse(message, status=429)
        response["Retry-After"] = "600"
        response["Cache-Control"] = "no-store"
        return response


    language = getattr(
        request, "LANGUAGE_CODE", "tr"
    ).lower().split("-")[0]

    if language not in {"tr", "en", "ar"}:
        language = "tr"

    full_name = " ".join(
        request.POST.get("full_name", "").split()
    )

    raw_phone = request.POST.get("phone_number", "").strip()

    raw_phone = raw_phone.translate(
        str.maketrans(
            "\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669"
            "\u06f0\u06f1\u06f2\u06f3\u06f4\u06f5\u06f6\u06f7\u06f8\u06f9",
            "01234567890123456789",
        )
    )

    note = request.POST.get("note", "").strip()

    phone = re.sub(r"[\s().-]", "", raw_phone)

    def form_error():
        return render(
            request,
            "website/home.html",
            {
                "callback_enabled": settings.CALLBACK_ENABLED,
                "callback_error": True,
            },
            status=400,
        )

    # Honeypot spam protection
    if request.POST.get("website_url"):
        return HttpResponseBadRequest("Invalid request.")

    if not 3 <= len(full_name) <= 120:
        return form_error()

    if sum(ch.isalpha() for ch in full_name) < 2:
        return form_error()

    if not re.fullmatch(r"\+?[0-9]{10,15}", phone):
        return form_error()

    if phone.startswith("00"):
        phone = "+" + phone[2:]
    elif phone.startswith("0") and len(phone) == 11:
        phone = "+90" + phone[1:]
    elif phone.startswith("5") and len(phone) == 10:
        phone = "+90" + phone
    elif phone.startswith("90") and len(phone) == 12:
        phone = "+" + phone

    if len(note) > 500 or chr(0) in note:
        return form_error()

    # Remove expired callback requests
    purge_expired_callback_requests()

    # Prevent repeated records within five minutes
    recent = CallbackRequest.objects.filter(
        phone_number=phone,
        created_at__gte=timezone.now() - timedelta(minutes=5),
    ).exists()

    if not recent:
        CallbackRequest.objects.create(
            full_name=full_name,
            phone_number=phone,
            note=note,
            language=language,
            whatsapp_redirected=False,
        )

    from django.urls import reverse

    response = HttpResponseRedirect(
        reverse("website:home")
        + "?callback=success#callback-section"
    )
    response["Cache-Control"] = "no-store"

    return response


def callback_privacy(request):
    if not settings.CALLBACK_ENABLED:
        raise Http404()

    return render(request, "website/callback_privacy.html")

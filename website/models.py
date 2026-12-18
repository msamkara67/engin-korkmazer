from django.db import models

# Create your models here.

class CallbackRequest(models.Model):

    full_name = models.CharField(max_length=120)
    phone_number = models.CharField(max_length=25)

    note = models.TextField(
        max_length=500,
        blank=True,
        default="",
    )

    language = models.CharField(
        max_length=2,
        choices=[
            ("tr", "Turkish"),
            ("en", "English"),
            ("ar", "Arabic"),
        ],
        default="tr",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
    )

    whatsapp_redirected = models.BooleanField(
        default=False,
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Callback Request"
        verbose_name_plural = "Callback Requests"

    def __str__(self):
        return self.full_name

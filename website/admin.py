from django.contrib import admin

# Register your models here.

from .models import CallbackRequest
from .callback_retention import (
    expired_callback_requests,
    purge_expired_callback_requests,
)


@admin.register(CallbackRequest)
class CallbackRequestAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "full_name",
        "phone_number",
        "note",
        "created_at",
        "language",
    )

    list_filter = (
        "language",
        "created_at",
    )

    search_fields = (
        "full_name",
        "phone_number",
    )

    readonly_fields = (
        "full_name",
        "phone_number",
        "note",
        "language",
        "created_at",
    )

    ordering = ("-created_at",)
    list_per_page = 50
    date_hierarchy = "created_at"

    def changelist_view(self, request, extra_context=None):
        if request.user.is_superuser:
            purge_expired_callback_requests()

        return super().changelist_view(
            request, extra_context=extra_context
        )

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        return queryset.exclude(
            pk__in=expired_callback_requests().values("pk")
        )

    def has_module_permission(self, request):
        return request.user.is_superuser

    def has_view_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser

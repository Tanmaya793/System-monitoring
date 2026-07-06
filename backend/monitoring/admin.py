from django.contrib import admin
from .models import SystemMetrics


@admin.register(SystemMetrics)
class SystemMetricsAdmin(admin.ModelAdmin):
    list_display = (
        "hostname",
        "cpu_usage",
        "memory_usage",
        "disk_usage",
        "created_at",
    )

    search_fields = ("hostname",)
    list_filter = ("hostname", "created_at")
    ordering = ("-created_at",)
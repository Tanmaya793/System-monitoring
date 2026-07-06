from django.urls import path

from .views import SystemMetricsAPIView

urlpatterns = [

    path(
        "metrics/",
        SystemMetricsAPIView.as_view(),
        name="metrics",
    ),

]
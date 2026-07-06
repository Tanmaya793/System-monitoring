from monitoring.models import SystemMetrics


class MetricsService:

    @staticmethod
    def create_metric(serializer):
        return serializer.save()

    @staticmethod
    def get_latest_metrics(limit=20):
        return SystemMetrics.objects.all()[:limit]
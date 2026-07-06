from django.db import models


class SystemMetrics(models.Model):
    hostname = models.CharField(max_length=100)

    cpu_usage = models.FloatField()
    memory_usage = models.FloatField()
    disk_usage = models.FloatField()

    cpu_frequency = models.FloatField()

    bytes_sent = models.BigIntegerField()
    bytes_received = models.BigIntegerField()

    uptime = models.BigIntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "System Metric"
        verbose_name_plural = "System Metrics"

    def __str__(self):
        return f"{self.hostname} | CPU {self.cpu_usage}% | {self.created_at:%Y-%m-%d %H:%M:%S}"
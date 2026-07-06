from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import SystemMetricsSerializer
from .services.metrics_service import MetricsService


class SystemMetricsAPIView(APIView):

    def get(self, request):
        metrics = MetricsService.get_latest_metrics()

        serializer = SystemMetricsSerializer(metrics, many=True)

        return Response(serializer.data)


    def post(self, request):

        serializer = SystemMetricsSerializer(data=request.data)

        if serializer.is_valid():

            MetricsService.create_metric(serializer)

            return Response(serializer.data,
                            status=status.HTTP_201_CREATED)

        return Response(serializer.errors,
                        status=status.HTTP_400_BAD_REQUEST)
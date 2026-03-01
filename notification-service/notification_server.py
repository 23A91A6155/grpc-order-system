import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import grpc
from concurrent import futures
import time

import services_pb2
import services_pb2_grpc

# ✅ ADDED: Health check imports
from grpc_health.v1 import health
from grpc_health.v1 import health_pb2
from grpc_health.v1 import health_pb2_grpc


class NotificationService(services_pb2_grpc.NotificationServiceServicer):

    def SubscribeNotifications(self, request_iterator, context):

        for notification in request_iterator:

            print("Received notification for order:", notification.order_id)

            yield services_pb2.NotificationAck(
                order_id=notification.order_id,
                ack_status="RECEIVED"
            )


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    services_pb2_grpc.add_NotificationServiceServicer_to_server(
        NotificationService(), server
    )

    # ✅ ADDED: Health check service
    health_servicer = health.HealthServicer()
    health_pb2_grpc.add_HealthServicer_to_server(health_servicer, server)

    health_servicer.set('NotificationService', health_pb2.HealthCheckResponse.SERVING)
    health_servicer.set('', health_pb2.HealthCheckResponse.SERVING)

    server.add_insecure_port("[::]:50053")
    server.start()

    print("Notification Service running on port 50053")

    server.wait_for_termination()


if __name__ == "__main__":
    serve()
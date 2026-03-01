from multiprocessing import context
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import grpc
from grpc import StatusCode
from concurrent import futures
import uuid

import services_pb2
import services_pb2_grpc

# ✅ ADDED: gRPC Health Check imports
from grpc_health.v1 import health
from grpc_health.v1 import health_pb2
from grpc_health.v1 import health_pb2_grpc


class OrderService(services_pb2_grpc.OrderServiceServicer):

    def CreateOrder(self, request, context):

        product_id = request.product_id
        quantity = request.quantity

        # Connect to Inventory Service
        inventory_addr = os.getenv("INVENTORY_SERVICE_ADDR", "localhost:50052")
        channel = grpc.insecure_channel(inventory_addr)
        inventory_stub = services_pb2_grpc.InventoryServiceStub(channel)

        inventory_response = inventory_stub.CheckInventory(
            services_pb2.CheckInventoryRequest(product_id=product_id)
        )

        stock = inventory_response.stock_level

        if stock >= quantity:
            order_id = str(uuid.uuid4())

            return services_pb2.CreateOrderResponse(
                order_id=order_id,
                status="Order Confirmed"
            )

        else:
            context.abort(
                grpc.StatusCode.FAILED_PRECONDITION,
                "Item out of stock"
            )


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    services_pb2_grpc.add_OrderServiceServicer_to_server(
        OrderService(), server
    )

    # ✅ ADDED: Health Check Service
    health_servicer = health.HealthServicer()
    health_pb2_grpc.add_HealthServicer_to_server(health_servicer, server)

    # Mark service as healthy
    health_servicer.set('OrderService', health_pb2.HealthCheckResponse.SERVING)
    health_servicer.set('', health_pb2.HealthCheckResponse.SERVING)
    server.add_insecure_port("[::]:50051")
    server.start()

    print("Order Service running on port 50051")

    server.wait_for_termination()


if __name__ == "__main__":
    serve()
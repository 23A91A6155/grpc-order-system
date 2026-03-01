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


class InventoryService(services_pb2_grpc.InventoryServiceServicer):

    def __init__(self):
        # Hardcoded stock data
        self.stock = {
            "product1": 10,
            "product2": 5
        }

    def CheckInventory(self, request, context):
        product_id = request.product_id
        stock_level = self.stock.get(product_id, 0)

        return services_pb2.CheckInventoryResponse(
            stock_level=stock_level
        )

    def SubscribeStockUpdates(self, request, context):
        product_id = request.product_id

        for i in range(2):
            stock_level = self.stock.get(product_id, 0)

            yield services_pb2.StockUpdate(
                product_id=product_id,
                stock_level=stock_level
            )

            time.sleep(2)


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    services_pb2_grpc.add_InventoryServiceServicer_to_server(
        InventoryService(), server
    )

    # ✅ ADDED: Health check service
    health_servicer = health.HealthServicer()
    health_pb2_grpc.add_HealthServicer_to_server(health_servicer, server)

    health_servicer.set('InventoryService', health_pb2.HealthCheckResponse.SERVING)
    health_servicer.set('', health_pb2.HealthCheckResponse.SERVING)

    server.add_insecure_port("[::]:50052")
    server.start()

    print("Inventory Service running on port 50052")

    server.wait_for_termination()


if __name__ == "__main__":
    serve()
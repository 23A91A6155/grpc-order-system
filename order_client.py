import grpc
import services_pb2
import services_pb2_grpc


def run():

    channel = grpc.insecure_channel("localhost:50051")

    stub = services_pb2_grpc.OrderServiceStub(channel)

    response = stub.CreateOrder(
        services_pb2.CreateOrderRequest(
            product_id="product1",
            quantity=2
        )
    )

    print("Order ID:", response.order_id)
    print("Status:", response.status)


if __name__ == "__main__":
    run()
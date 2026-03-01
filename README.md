# Distributed Order Processing System using gRPC Microservices

## Overview

This project implements a **distributed order processing system** using a **microservices architecture with gRPC communication**.
The system simulates a simplified **e-commerce backend** where different services collaborate to process customer orders efficiently.

The project demonstrates how modern backend systems use **gRPC, Protocol Buffers, Docker, and microservices** to build scalable and high-performance applications.

---

## Architecture

The system consists of **three independent microservices**:

1. **Order Service**
2. **Inventory Service**
3. **Notification Service**

These services communicate with each other using **gRPC (Google Remote Procedure Call)**.

```
Client
   |
   v
Order Service (Port 50051)
   |
   v
Inventory Service (Port 50052)

Order Service
   |
   v
Notification Service (Port 50053)
```

---

## Microservices Description

### 1. Order Service

The **Order Service** is the main entry point for creating orders.

Responsibilities:

* Accept order requests from the client
* Check product availability from Inventory Service
* Generate order confirmation
* Send notifications to Notification Service

RPC Implemented:

```
CreateOrder(CreateOrderRequest) returns (CreateOrderResponse)
```

---

### 2. Inventory Service

The **Inventory Service** manages product stock levels.

Responsibilities:

* Check product availability
* Provide stock updates
* Handle product inventory information

RPC Implemented:

```
CheckInventory(CheckInventoryRequest) returns (CheckInventoryResponse)
SubscribeStockUpdates(StockRequest) returns (stream StockUpdate)
```

---

### 3. Notification Service

The **Notification Service** handles system notifications.

Responsibilities:

* Receive order updates
* Send acknowledgements
* Maintain communication with services

RPC Implemented:

```
SubscribeNotifications(stream NotificationRequest) returns (stream NotificationAck)
```

---

## Key Features

* Microservices architecture
* High-performance gRPC communication
* Protocol Buffers for efficient serialization
* Unary RPC implementation
* Server Streaming RPC implementation
* Bidirectional Streaming RPC implementation
* Docker containerization
* Docker Compose orchestration
* Modular and scalable system design

---

## Technologies Used

* **Python**
* **gRPC**
* **Protocol Buffers**
* **Docker**
* **Docker Compose**
* **Microservices Architecture**

---

## Project Structure

```
grpc-order-system
│
├── order-service
│   ├── order_server.py
│   ├── services_pb2.py
│   ├── services_pb2_grpc.py
│   └── Dockerfile
│
├── inventory-service
│   ├── inventory_server.py
│   ├── services_pb2.py
│   ├── services_pb2_grpc.py
│   └── Dockerfile
│
├── notification-service
│   ├── notification_server.py
│   ├── services_pb2.py
│   ├── services_pb2_grpc.py
│   └── Dockerfile
│
├── protos
│   └── services.proto
│
├── docker-compose.yml
├── .env.example
├── performance_report.md
├── order_client.py
└── README.md
```

---

## Setup Instructions

### 1. Clone the Repository

```
git clone https://github.com/yourusername/grpc-order-system.git
cd grpc-order-system
```

---

### 2. Install Dependencies

```
pip install grpcio grpcio-tools
```

---

### 3. Generate gRPC Files (if needed)

```
python -m grpc_tools.protoc -I protos --python_out=. --grpc_python_out=. protos/services.proto
```

---

## Running the Services (Without Docker)

Start each service in a separate terminal.

### Start Inventory Service

```
python inventory-service/inventory_server.py
```

### Start Order Service

```
python order-service/order_server.py
```

### Start Notification Service

```
python notification-service/notification_server.py
```

---

## Running with Docker

Start the entire system using Docker Compose.

```
docker-compose up --build
```

This will:

* Build all service images
* Start all microservices
* Enable communication between services

---

## Testing the System

Run the client script:

```
python order_client.py
```

Example Output:

```
Order ID: 8f3b9a90-xxxx-xxxx
Status: Order Confirmed
```

If stock is insufficient:

```
Status: Insufficient Stock
```

---

## Performance Comparison (gRPC vs REST)

gRPC offers several advantages over REST APIs:

| Feature       | gRPC              | REST    |
| ------------- | ----------------- | ------- |
| Data Format   | Binary (Protobuf) | JSON    |
| Speed         | Faster            | Slower  |
| Network Usage | Lower             | Higher  |
| Streaming     | Built-in          | Limited |

gRPC is ideal for **high-performance internal service communication** in large distributed systems.

---

## Future Improvements

Possible enhancements include:

* Add persistent database support
* Implement authentication and authorization
* Add service discovery
* Deploy using Kubernetes
* Implement distributed logging and monitoring

---

## Conclusion

This project demonstrates how modern backend systems use **gRPC and microservices architecture** to build scalable, efficient, and high-performance distributed applications.

It highlights:

* Efficient service-to-service communication
* Modular system design
* Containerized deployment using Docker

---

## Author

**Akhila Paraselli**


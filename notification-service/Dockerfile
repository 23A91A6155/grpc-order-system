FROM python:3.10

WORKDIR /app

COPY . /app

RUN pip install grpcio grpcio-tools grpcio-health-checking
RUN apt-get update && apt-get install -y wget \
    && wget -qO /usr/local/bin/grpc-health-probe https://github.com/grpc-ecosystem/grpc-health-probe/releases/download/v0.4.19/grpc_health_probe-linux-amd64 \
    && chmod +x /usr/local/bin/grpc-health-probe
CMD ["python", "notification_server.py"]
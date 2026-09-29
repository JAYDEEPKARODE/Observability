import json
from kafka import KafkaProducer


def save_log(trace_id, user_id, service, endpoint, method, log_status, status_code, message, error_type=None, error_message=None):
    try:

        producer = KafkaProducer(
            # Use localhost:9092 when Django is running directly on your machine.
            # Use kafka:9092 when Django is running inside Docker Compose.
            bootstrap_servers="kafka:9092",
            value_serializer=lambda value: json.dumps(value).encode("utf-8")
        )

        log_data = {
            "trace_id": trace_id,
            "user_id": user_id,
            "service": service,
            "endpoint": endpoint,
            "method": method,
            "status": log_status,
            "status_code": status_code,
            "message": message,
            "error_type": error_type,
            "error_message": error_message
        }

        producer.send("logs", value=log_data)
        producer.flush()
        producer.close()

        print("Log sent to Kafka:", log_data)

    except Exception as e:
        print("Kafka logging error:", str(e))
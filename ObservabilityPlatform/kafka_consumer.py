import os
import json
import django
from kafka import KafkaConsumer


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ObservabilityPlatform.settings")

django.setup()


from infolog.models import InfoLog


consumer = KafkaConsumer(
    "logs",
    # bootstrap_servers="localhost:9092",
    bootstrap_servers="kafka:9092",
    auto_offset_reset="earliest",
    enable_auto_commit=False,
    group_id="observability-consumer",
    value_deserializer=lambda value: value.decode("utf-8")
)


print("Kafka consumer started...")
print("Waiting for messages...")


for message in consumer:

    try:

        log_data = json.loads(message.value)

        print("Received log:")
        print(log_data)

        InfoLog.objects.create(
            trace_id=log_data.get("trace_id"),
            user_id=log_data.get("user_id"),
            service=log_data.get("service"),
            endpoint=log_data.get("endpoint"),
            method=log_data.get("method"),
            status=log_data.get("status"),
            status_code=log_data.get("status_code"),
            message=log_data.get("message"),
            error_type=log_data.get("error_type"),
            error_message=log_data.get("error_message")
        )

        consumer.commit()

        print("Log saved successfully in PostgreSQL")
        print("--------------------------------")

    except json.JSONDecodeError:
        print("Invalid JSON message received:")
        print(message.value)
        print("--------------------------------")

    except Exception as e:
        print("Error while saving log:")
        print(str(e))
        print("--------------------------------")
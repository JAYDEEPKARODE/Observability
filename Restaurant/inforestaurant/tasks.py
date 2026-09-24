from celery import shared_task


@shared_task
def send_order_confirmation_email(order_data):

    print("-----------------------------------")
    print("Sending order confirmation email...")
    print("Order ID:", order_data["order_id"])
    print("User ID:", order_data["user_id"])
    print("Item:", order_data["item"])
    print("Quantity:", order_data["quantity"])
    print("Amount:", order_data["amount"])
    print("Order confirmation email sent successfully")
    print("-----------------------------------")

    return "Email sent successfully"

import time

from celery import shared_task
from django.core.mail import send_mail


def send_order_email_normal(order_data):

    start_time = time.time()

    subject = "Order Confirmation"

    message = f"""
Hello,

Your order has been created successfully.

Order ID: {order_data["order_id"]}
Item: {order_data["item"]}
Quantity: {order_data["quantity"]}
Amount: ₹{order_data["amount"]}

Thank you!
"""

    send_mail(
        subject=subject,
        message=message,
        from_email=None,
        recipient_list=["jaydeepkarode5656@gmail.com"],
        fail_silently=False
    )

    end_time = time.time()

    print(
        f"Normal SMTP email completed in: "
        f"{end_time - start_time:.2f} seconds"
    )

    return True


@shared_task
def send_order_email_celery(order_data):

    start_time = time.time()

    subject = "Order Confirmation"

    message = f"""
Hello,

Your order has been created successfully.

Order ID: {order_data["order_id"]}
Item: {order_data["item"]}
Quantity: {order_data["quantity"]}
Amount: ₹{order_data["amount"]}

Thank you!
"""

    send_mail(
        subject=subject,
        message=message,
        from_email=None,
        recipient_list=["jaydeepkarode5656@gmail.com"],
        fail_silently=False
    )

    end_time = time.time()

    print(
        f"Celery SMTP email completed in: "
        f"{end_time - start_time:.2f} seconds"
    )

    return True


from .mailer import send_local_mail
from .models import Notification


def create_notification(user, subject, message):
    notification = Notification.objects.create(
        recipient=user,
        subject=subject,
        message=message,
    )
    send_local_mail(user.email, subject, message)
    return notification


def send_order_confirmation(order, payment):
    subject = f"Order #{order.id} confirmed"
    message = f"Your payment of {payment.amount} was successful."
    return create_notification(order.customer, subject, message)


def send_order_cancelled_notification(order):
    subject = f"Order #{order.id} cancelled"
    message = "Your order and payment refund have been processed."
    return create_notification(order.customer, subject, message)

from django.core.mail import send_mail


def send_local_mail(recipient_email, subject, message):
    send_mail(
        subject,
        message,
        "noreply@shopflow.local",
        [recipient_email],
        fail_silently=True,
    )

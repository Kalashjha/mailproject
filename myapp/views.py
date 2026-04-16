from django.core.mail import send_mail
from django.http import HttpResponse

def send_test_email(request):
    subject = 'Test Email from Django'
    message = 'Hello! This is a test email sent from Django using Gmail.'
    from_email = 'kalashjha2010@gmail.com'  # replace with your Gmail
    recipient_list = ['bhattmayank752006@gmail.com','kalashjha380@gmail.com','kalashjha2004@gmail.com']  # replace with recipient

    try:
        send_mail(subject, message, from_email, recipient_list)
        return HttpResponse("Email sent successfully!")
    except Exception as e:
        return HttpResponse(f"Failed to send email: {e}")

from django.urls import path
from .views import inbox, send_message

app_name = 'messages'

urlpatterns = [

    path('inbox/', inbox, name="inbox"),
    path('new/', inbox, name="message_new"),
    path('details/<int:message_id>/', inbox, name='message_detail'),
    path('reply/<int:id>/', send_message, name="send_reply"),]
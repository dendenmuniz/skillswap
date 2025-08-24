from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Message
from user_profiles.models import UserProfile
from django.contrib.auth.decorators import login_required
from .forms import NewMessageForm, ReplyMessageForm


@login_required
def inbox(request, message_id=None):
    current_profile = get_object_or_404(UserProfile, user=request.user)
    user_messages = Message.objects.filter(user_receiver=current_profile).order_by('-sent_at')
    
    selected_message = None
    form = None
    show_new_form = False
    show_reply_form = False

    if request.path.endswith('/new/'):
        show_new_form = True
        if request.method == 'POST':
            form = NewMessageForm(request.POST)
            if form.is_valid():
                msg = form.save(commit=False)
                msg.user_sender = current_profile
                msg.is_read = False
                msg.is_open = True
                msg.save()
                messages.success(request, "Message sent successfully.")
                return redirect('dj_skillswap_app:inbox')
        else:
            form = NewMessageForm()
    elif message_id:
        selected_message = get_object_or_404(Message, pk=message_id, user_receiver=current_profile)
        show_reply_form = True
        if not selected_message.is_read:
            selected_message.is_read = True
            selected_message.save()

        if request.method == "POST":
            form = ReplyMessageForm(request.POST)
            if form.is_valid():
                reply = form.save(commit=False)
                reply.user_sender = current_profile
                reply.user_receiver = selected_message.user_sender
                # reply.parent_message = selected_message
                reply.save()
                messages.success(request, "Reply sent successfully!")
                return redirect('dj_skillswap_app:inbox_detail', message_id=selected_message.pk)
        else:
            form = ReplyMessageForm(initial={'subject': f"Re: {selected_message.subject}"})

    return render(request, 'dj_skillswap_app/inbox.html', {
        'user_messages': user_messages,
        'selected_message': selected_message,
        'form': form,
        'show_new_form': show_new_form,
        'show_reply_form': show_reply_form,
    })

@login_required
def send_message(request, id):
    reciever_profile = get_object_or_404(UserProfile, id=id)
    current_profile = get_object_or_404(UserProfile, user=request.user)

    if request.method == "POST":
        message_form = NewMessageForm(data=request.POST)

        if message_form.is_valid():
            message = message_form.save(commit=False)
            message.user_sender = current_profile
            message.user_receiver = reciever_profile
            message.save()
            messages.success(request, "Message sent successfully!")
            return redirect("dj_skillswap_app:inbox")
        else:
            messages.error(request, "It happend an error while sending your message.")
    else:
        message_form = NewMessageForm(initial={
            'user_receiver': reciever_profile.user.pk
        }, hide_receiver=True)

    return render(request,"dj_skillswap_app/send_message.html", {"message_form": message_form, "reciever_profile": reciever_profile})

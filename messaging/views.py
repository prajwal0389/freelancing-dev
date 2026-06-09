from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q
from .models import Message
from django import forms

class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Type your message here...'}),
        }

@login_required
def inbox(request):
    """Display user's inbox"""
    # Get all messages where the user is either sender or recipient
    user_messages = Message.objects.filter(
        Q(sender=request.user) | Q(recipient=request.user)
    ).order_by('-created_at')

    # Get unique users the current user has conversed with
    conversation_partners = set()
    for msg in user_messages:
        if msg.sender == request.user:
            conversation_partners.add(msg.recipient)
        else:
            conversation_partners.add(msg.sender)

    # Get partners with unread messages
    unread_messages = Message.objects.filter(recipient=request.user, is_read=False)
    partners_with_unread = set(msg.sender for msg in unread_messages)

    context = {
        'user_messages': user_messages,
        'conversation_partners': conversation_partners,
        'partners_with_unread': partners_with_unread,
    }
    return render(request, 'messaging/inbox.html', context)

@login_required
def send_message(request, recipient_id):
    """Send a message to another user"""
    recipient = get_object_or_404(User, id=recipient_id)

    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.recipient = recipient
            message.save()
            messages.success(request, f'Message sent to {recipient.username}!')
            return redirect('messaging:inbox')
    else:
        form = MessageForm()

    context = {
        'form': form,
        'recipient': recipient,
    }
    return render(request, 'messaging/send_message.html', context)

@login_required
def conversation(request, user_id):
    """Display conversation with a specific user"""
    other_user = get_object_or_404(User, id=user_id)

    # Get all messages between current user and the other user
    conversation_messages = Message.objects.filter(
        (Q(sender=request.user) & Q(recipient=other_user)) |
        (Q(sender=other_user) & Q(recipient=request.user))
    ).order_by('created_at')

    # Mark messages as read
    unread_messages = conversation_messages.filter(is_read=False, recipient=request.user)
    for msg in unread_messages:
        msg.is_read = True
        msg.save()

    # Form for sending a new message
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.recipient = other_user
            message.save()
            return redirect('messaging:conversation', user_id=user_id)
    else:
        form = MessageForm()

    context = {
        'conversation_messages': conversation_messages,
        'other_user': other_user,
        'form': form,
    }
    return render(request, 'messaging/conversation.html', context)

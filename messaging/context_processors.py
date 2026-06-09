from .models import Message

def unread_message_count(request):
    """Add unread message count to context for all templates"""
    if request.user.is_authenticated:
        unread_count = Message.get_unread_count(request.user)
        return {'unread_message_count': unread_count}
    return {'unread_message_count': 0}

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Message

@login_required
def message_list(request):
    messages = Message.objects.filter(receiver=request.user).order_by('-created_at')
    return render(request, 'messages/list.html', {'messages': messages})

@login_required
def message_detail(request, pk):
    message = get_object_or_404(Message, pk=pk, receiver=request.user)
    message.is_read = True
    message.save()
    return render(request, 'messages/detail.html', {'message': message})

@login_required
def delete_message(request, pk):
    message = get_object_or_404(Message, pk=pk, receiver=request.user)
    message.delete()
    return redirect('message_list')

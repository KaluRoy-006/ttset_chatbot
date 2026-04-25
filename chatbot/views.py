from django.shortcuts import render
from django.http import JsonResponse
from .chatbot_engine import get_bot_response
from .models import ChatLog
import json

def index(request):
    return render(request, 'chatbot/index.html')

def chat_api(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user_message = data.get('message', '')
        bot_response = get_bot_response(user_message)
        ChatLog.objects.create(
            user_message=user_message,
            bot_response=bot_response
        )
        return JsonResponse({'response': bot_response})
    return JsonResponse({'error': 'Invalid request'}, status=400)
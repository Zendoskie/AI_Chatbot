from django.conf import settings
from django.http import JsonResponse, HttpRequest
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt

from .services import get_gemini_response


def chat_page(request: HttpRequest):
    return render(request, 'chatbot/chat.html', {
        'bot_name': 'DonAI',
    })


@csrf_exempt
@require_http_methods(["POST"]) 
def chat_api(request: HttpRequest):
    try:
        import json
        body = json.loads(request.body.decode('utf-8'))
        user_message = (body.get('message') or '').strip()
        if not user_message:
            return JsonResponse({'error': 'Empty message'}, status=400)

        if not getattr(settings, 'GOOGLE_API_KEY', ''):
            return JsonResponse({'error': 'Missing GOOGLE_API_KEY in environment'}, status=500)

        reply = get_gemini_response(user_message)
        return JsonResponse({'reply': reply})
    except Exception as exc:
        return JsonResponse({'error': str(exc)}, status=500)

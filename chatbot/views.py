from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
import traceback
import sys

from .responder import generate_response


def chat_page(request):
    return render(request, 'chatbot/chat.html')


@csrf_exempt
def api_chat(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)

    try:
        data = json.loads(request.body.decode('utf-8'))
        msg = data.get('message', '').strip()
        if not msg:
            return JsonResponse({'error': 'Empty message'}, status=400)

        response_text, source = generate_response(msg)
        return JsonResponse({'reply': response_text, 'source': source})

    except Exception as e:
        # Print full traceback to dev console (useful)
        print('--- Exception in api_chat ---', file=sys.stderr)
        traceback.print_exc()
        # Return safe error message to frontend
        return JsonResponse({'error': str(e)}, status=500)

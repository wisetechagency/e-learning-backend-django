import json
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
from django.conf import settings
import stripe

@csrf_exempt
def stripe_webhook(request):
    payload = request.body
    sig_header = request.META['HTTP_STRIPE_SIGNATURE']
    event = stripe.Webhook.construct_event(payload, sig_header, settings.STRIPE_WH_SECRET)

    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        # এখানে ব্যবহারকারীর সাবস্ক্রিপশন বা পেমেন্ট স্টেটাস আপডেট করুন

    return HttpResponse(status=200)

from django.views import View
from django.http import JsonResponse
import stripe
from django.conf import settings

stripe.api_key = settings.STRIPE_SECRET_KEY

class CreateCheckoutSessionView(View):
    def post(self, request, *args, **kwargs):
        YOUR_DOMAIN = "http://127.0.0.1:8000"
        try:
            checkout_session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=[
                    {
                        'price_data': {
                            'currency': 'usd',
                            'product_data': {
                                'name': 'Test Course',
                            },
                            'unit_amount': 2000,
                        },
                        'quantity': 1,
                    },
                ],
                mode='payment',
                success_url=YOUR_DOMAIN + '/payment/success/',
                cancel_url=YOUR_DOMAIN + '/payment/cancel/',
            )
            return JsonResponse({'id': checkout_session.id, 'url': checkout_session.url})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

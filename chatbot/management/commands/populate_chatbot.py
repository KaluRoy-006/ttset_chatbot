from django.core.management.base import BaseCommand
from chatbot.models import ChatRule, FallbackResponse


class Command(BaseCommand):
    help = 'Populate the chatbot with sample data'

    def handle(self, *args, **options):
        # Clear existing data
        ChatRule.objects.all().delete()
        FallbackResponse.objects.all().delete()

        # Add sample chat rules
        sample_rules = [
            {
                'keyword': 'hello',
                'response': 'Hi there! Welcome to TTSET Chatbot. How can I help you today?'
            },
            {
                'keyword': 'hi',
                'response': 'Hey! What can I assist you with?'
            },
            {
                'keyword': 'help',
                'response': 'I\'m here to help! I can answer questions about our services. What would you like to know?'
            },
            {
                'keyword': 'ttset',
                'response': 'TTSET GLOBAL LTD is a leading service provider dedicated to excellence and customer satisfaction.'
            },
            {
                'keyword': 'services',
                'response': 'TTSET offers a wide range of professional services. What specific service are you interested in?'
            },
            {
                'keyword': 'contact',
                'response': 'You can reach us via phone, email, or visit our office. Would you like more contact information?'
            },
            {
                'keyword': 'price',
                'response': 'Pricing varies depending on the service. Please contact our sales team for a detailed quote.'
            },
            {
                'keyword': 'thank',
                'response': 'You\'re welcome! Is there anything else I can help you with?'
            },
            {
                'keyword': 'bye',
                'response': 'Goodbye! Thanks for chatting with us. Have a great day!'
            },
            {
                'keyword': 'hours',
                'response': 'Our business hours are Monday to Friday, 9 AM to 6 PM. We\'re closed on weekends.'
            },
        ]

        for rule_data in sample_rules:
            ChatRule.objects.create(**rule_data)
            self.stdout.write(
                self.style.SUCCESS(f'✓ Added rule: {rule_data["keyword"]}')
            )

        # Add fallback response
        fallback = FallbackResponse.objects.create(
            message='Sorry, I do not understand your question. Please contact TTSET GLOBAL LTD at support@ttset.com or call us for assistance.'
        )
        self.stdout.write(
            self.style.SUCCESS('✓ Added fallback response')
        )

        self.stdout.write(
            self.style.SUCCESS('\n✅ Chatbot populated successfully!')
        )

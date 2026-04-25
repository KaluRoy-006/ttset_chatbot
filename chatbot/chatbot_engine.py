from .models import ChatRule, FallbackResponse

def get_bot_response(user_message):
    message = user_message.lower().strip()
    rules = ChatRule.objects.filter(is_active=True)
    for rule in rules:
        if rule.keyword.lower() in message:
            return rule.response
    fallback = FallbackResponse.objects.first()
    return fallback.message if fallback else "Sorry, I do not understand your question. Please contact TTSET GLOBAL LTD."
from django.contrib import admin
from .models import ChatRule, FallbackResponse, ChatLog

@admin.register(ChatRule)
class ChatRuleAdmin(admin.ModelAdmin):
    list_display = ('keyword', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('keyword', 'response')

@admin.register(FallbackResponse)
class FallbackResponseAdmin(admin.ModelAdmin):
    list_display = ('message', 'created_at')
    search_fields = ('message',)

@admin.register(ChatLog)
class ChatLogAdmin(admin.ModelAdmin):
    list_display = ('user_message', 'bot_response', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user_message', 'bot_response')
    readonly_fields = ('created_at',)

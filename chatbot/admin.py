from django.contrib import admin
from .models import FAQ, Memory

@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question','created_at')
    search_fields = ('question','answer')

@admin.register(Memory)
class MemoryAdmin(admin.ModelAdmin):
    list_display = ('user_question','timestamp','reviewed')
    search_fields = ('user_question',)
    list_filter = ('reviewed',)

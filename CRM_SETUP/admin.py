from django.contrib import admin
from .models import Client

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("id", "client_name", "item_name", "start_date", "end_date", "amount")
    search_fields = ("client_name", "item_name")
    list_filter = ("start_date", "end_date")

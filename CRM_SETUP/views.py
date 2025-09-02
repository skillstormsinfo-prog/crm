from django.shortcuts import render,redirect
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.http import HttpResponse
import openpyxl

from .models import Client

class ClientListView(ListView):
    model = Client
    template_name = "CRM_SETUP/client_list.html"
    context_object_name = "clients"


class ClientCreateView(CreateView):
    model = Client
    fields = ['client_name', 'item_name', 'phone_number', 'start_date', 'end_date', 'amount']
    template_name = "CRM_SETUP/client_form.html"
    success_url = reverse_lazy('client_list')


class ClientUpdateView(UpdateView):
    model = Client
    fields = ['client_name', 'item_name', 'phone_number', 'start_date', 'end_date', 'amount']
    template_name = "CRM_SETUP/client_form.html"
    success_url = reverse_lazy('client_list')


class ClientDeleteView(DeleteView):
    model = Client
    template_name = "CRM_SETUP/client_confirm_delete.html"
    success_url = reverse_lazy('client_list')


def export_clients_excel(request):
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.append(["S.No", "Client Name", "Item Name","Phone No", "Start Date", "End Date", "Amount"])

    clients = Client.objects.all()
    for i, client in enumerate(clients, start=1):
        sheet.append([
            i,
            client.client_name,
            client.item_name,
            client.phone_number,
            client.start_date,
            client.end_date,
            float(client.amount),
        ])

    response = HttpResponse(content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    response["Content-Disposition"] = 'attachment; filename="clients.xlsx"'
    workbook.save(response)
    return response

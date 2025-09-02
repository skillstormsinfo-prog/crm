from django.db import models

class Client(models.Model):
    client_name = models.CharField(max_length=200)
    item_name = models.CharField(max_length=200)
    phone_number = models.CharField(max_length=10, blank=True, null=True)
    start_date = models.DateField()
    end_date = models.DateField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.client_name

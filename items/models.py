from django.db import models


class Item(models.Model):
    LOST = 'lost'
    FOUND = 'found'

    STATUS_CHOICES = [
        (LOST, 'Lost'),
        (FOUND, 'Found'),
    ]

    item_name = models.CharField(max_length=150)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    category = models.CharField(max_length=100)
    description = models.TextField()
    location = models.CharField(max_length=200)
    date_of_incident = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.item_name} ({self.status})"
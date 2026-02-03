from django.db import models

class Contact(models.Model):
    STATUS_CHOICES = [
        ('NEW', 'New'),
        ('READ', 'Read'),
        ('CLOSED', 'Closed'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='NEW'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

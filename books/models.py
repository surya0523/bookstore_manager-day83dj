# books/models.py
from django.db import models
from django.urls import reverse

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    discount_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)

    def get_absolute_url(self):
        return reverse('book_detail', kwargs={'pk': self.pk})

    def discounted_price(self):
        return self.price * (1 - self.discount_percentage / 100)

    def __str__(self):
        return self.title
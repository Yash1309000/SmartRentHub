from django.db import models
from django.contrib.auth.models import User


class RentalItem(models.Model):

    liked_by = models.ManyToManyField(
        User,
        related_name='favorites',
        blank=True
    )

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True
    )

    title = models.CharField(
        max_length=200
    )

    description = models.TextField()

    price = models.IntegerField()

    location = models.CharField(
        max_length=100
    )

    category = models.CharField(
        max_length=50,
        default='Electronics'
    )

    image = models.ImageField(
        upload_to='rentals/',
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        default='Available'
    )

    def __str__(self):
        return self.title


# ==========================
# Rental Request Model
# ==========================

class RentalRequest(models.Model):

    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    )

    item = models.ForeignKey(
        RentalItem,
        on_delete=models.CASCADE
    )

    requester = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    requested_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.requester.username} - {self.item.title}"


# ==========================
# Review Model
# ==========================

class Review(models.Model):

    item = models.ForeignKey(
        RentalItem,
        on_delete=models.CASCADE
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    rating = models.IntegerField()

    comment = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.item.title}"
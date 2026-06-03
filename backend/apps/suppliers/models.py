from django.db import models


class Supplier(models.Model):

    name = models.CharField(max_length=255)

    mobile = models.CharField(
        max_length=15,
        blank=True,
        null=True
    )

    gst_number = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    address = models.TextField(
        blank=True,
        null=True
    )

    city = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    state = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name
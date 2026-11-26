from django.db import models


class Guest(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=30)

    created_at = models.DateTimeField(auto_now_add=True)

    rsvp = models.CharField(
        max_length=10,
        choices=[
            ('waiting', 'Ҷавоб надодааст'),
            ('yes', 'Меояд'),
            ('no', 'Наметавонад биёяд'),
        ],
        default='waiting'
    )

    responded_at = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.first_name + ' ' + self.last_name
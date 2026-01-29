from django.db import models

class Airport(models.Model):
    airport_code = models.CharField(max_length=3, unique=True)
    left_node = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='right_nodes'
    )
    right_node = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='left_nodes'
    )
    duration = models.IntegerField()

    def __str__(self):
        return self.airport_code

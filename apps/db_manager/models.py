from django.db import models


class User(models.Model):
    username = models.CharField(max_length=255, unique=True)
    join_date = models.DateTimeField()

    class Meta:
        db_table = "user"


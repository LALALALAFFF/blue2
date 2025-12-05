from django.db import models

# Create your models here.
from django.db import models


class PlayerBasic(models.Model):
    username = models.CharField(max_length=50)
    gender = models.CharField(max_length=10)
    age = models.IntegerField()
    region = models.CharField(max_length=50)
    register_time = models.DateTimeField()
    last_login = models.DateTimeField()

    def __str__(self):
        return self.username


class PlayerEvent(models.Model):
    player = models.ForeignKey(PlayerBasic, on_delete=models.CASCADE)
    username = models.CharField(max_length=50)
    event_type = models.CharField(max_length=50)
    event_time = models.DateTimeField()
    event_data = models.TextField()

    def __str__(self):
        return f"{self.username}-{self.event_type}"


class PlayerClickEvent(models.Model):
    player = models.ForeignKey(PlayerBasic, on_delete=models.CASCADE)
    button = models.CharField(max_length=50)
    info = models.TextField()
    click_time = models.DateTimeField()


class PlayerBattleEvent(models.Model):
    player = models.ForeignKey(PlayerBasic, on_delete=models.CASCADE)
    battle_id = models.CharField(max_length=100)
    result = models.CharField(max_length=20)     # win / lose
    duration = models.IntegerField()             # seconds
    score = models.IntegerField()
    event_time = models.DateTimeField()


class PlayerPurchase(models.Model):
    player = models.ForeignKey(PlayerBasic, on_delete=models.CASCADE)
    amount = models.FloatField()
    item = models.CharField(max_length=100)
    currency = models.CharField(max_length=20)
    purchase_time = models.DateTimeField()


class EventErrorLog(models.Model):
    player = models.ForeignKey(PlayerBasic, on_delete=models.CASCADE, null=True)
    event_type = models.CharField(max_length=50)
    raw_data = models.TextField()
    error_message = models.TextField()
    error_time = models.DateTimeField()


class EventQueue(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('done', 'Done'),
    ]

    player = models.ForeignKey(PlayerBasic, on_delete=models.CASCADE)
    event_type = models.CharField(max_length=50)
    raw_data = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    enqueue_time = models.DateTimeField()
    update_time = models.DateTimeField()
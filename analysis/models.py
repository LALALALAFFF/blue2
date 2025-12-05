from django.db import models
from player.models import PlayerBasic


class PlayerFeatureVector(models.Model):
    player = models.ForeignKey(PlayerBasic, on_delete=models.CASCADE)
    total_play_time = models.FloatField()
    login_frequency = models.IntegerField()
    consume_amount = models.FloatField()
    battle_count = models.IntegerField()
    win_rate = models.FloatField()
    social_interaction = models.FloatField()
    interest_vector = models.JSONField()   # 推荐 JSON 类型

    def __str__(self):
        return f"FeatureVector - {self.player.username}"


class PlayerClusterResult(models.Model):
    player = models.ForeignKey(PlayerBasic, on_delete=models.CASCADE)
    cluster_id = models.IntegerField()
    algorithm = models.CharField(max_length=50)
    model_version = models.CharField(max_length=50)
    score_vector = models.JSONField()
    update_time = models.DateTimeField()
    player_tag = models.CharField(max_length=50, default='', blank=True)

    def __str__(self):
        return f"{self.player.username}-Cluster:{self.cluster_id}"


class PlayerTag(models.Model):
    tag_name = models.CharField(max_length=50)
    tag_type = models.CharField(max_length=50)
    description = models.TextField()
    create_time = models.DateTimeField()

    def __str__(self):
        return self.tag_name


class PlayerTagMapping(models.Model):
    player = models.ForeignKey(PlayerBasic, on_delete=models.CASCADE)
    tag = models.ForeignKey(PlayerTag, on_delete=models.CASCADE)
    source = models.CharField(max_length=50)
    assign_time = models.DateTimeField()
from django.core.management.base import BaseCommand
from django.utils import timezone


from analysis.models import (
    PlayerFeatureVector,
    PlayerClusterResult,
    PlayerTag,
    PlayerTagMapping
)
import pandas as pd
from sklearn.cluster import KMeans
import json

# ====================
#   标签生成函数 —— 使用你的规则
# ====================
def assign_tag(feature_row):
    play = feature_row[0]
    login = feature_row[1]
    consume = feature_row[2]
    battle = feature_row[3]
    win = feature_row[4]
    social = feature_row[5]

    if consume > 500:
        if play > 100 and login > 10:
            return "氪金大佬"
        return "中度付费玩家"

    if battle > 100 and win > 0.55:
        return "PVP 重度玩家"

    if social > 50:
        return "社交型玩家"

    if play > 90 or login > 10:
        return "高活跃玩家"

    if play < 20 and login < 3:
        return "低活跃玩家"

    return "普通玩家"


# ====================
#   聚类命令类
# ====================
class Command(BaseCommand):
    help = 'Run clustering on player feature vectors'

    def handle(self, *args, **kwargs):

        qs = PlayerFeatureVector.objects.all()
        data = []
        player_ids = []

        for pfv in qs:
            player_ids.append(pfv.player_id)

            iv = pfv.interest_vector
            if isinstance(iv, str):
                try:
                    interest_vector = json.loads(iv)
                except json.JSONDecodeError:
                    interest_vector = []
            elif isinstance(iv, list):
                interest_vector = iv
            else:
                interest_vector = []

            feature = [
                pfv.total_play_time,
                pfv.login_frequency,
                pfv.consume_amount,
                pfv.battle_count,
                pfv.win_rate,
                pfv.social_interaction
            ] + interest_vector

            data.append(feature)

        if not data:
            self.stdout.write(self.style.ERROR("No feature vector data found."))
            return

        df = pd.DataFrame(data)

        # ========= 聚类（3类） ============
        kmeans = KMeans(n_clusters=3, random_state=42)
        df['cluster'] = kmeans.fit_predict(df)

        # ========= 保存聚类结果 ============
        for i, player_id in enumerate(player_ids):
            cluster_id = int(df.iloc[i]['cluster'])
            feature_row = df.iloc[i]

            # ---- 生成标签 ----
            tag_name = assign_tag(feature_row)

            # ---- 标签不存在则创建 ----
            tag_obj, _ = PlayerTag.objects.get_or_create(
                tag_name=tag_name,
                defaults={"create_time": timezone.now()}
            )

            # ---- 保存聚类结果 ----
            PlayerClusterResult.objects.update_or_create(
                player_id=player_id,
                defaults={
                    'cluster_id': cluster_id,
                    'algorithm': 'KMeans',
                    'model_version': 'v1',
                    'score_vector': json.dumps(feature_row.tolist()),
                    'update_time': timezone.now(),
                    'player_tag': tag_name  # ← 记得写入
                }
            )

            # ---- 建立标签映射 ----
            PlayerTagMapping.objects.update_or_create(
                player_id=player_id,
                defaults={
                    'tag': tag_obj,
                    'assign_time': timezone.now(),
                }
            )

        self.stdout.write(self.style.SUCCESS('Clustering + Tagging finished and saved!'))

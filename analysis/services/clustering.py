import json
import numpy as np
from sklearn.cluster import KMeans
from analysis.models import PlayerFeatureVector

def run_player_clustering(n_clusters=5):
    # 1. 从数据库读取所有玩家的特征
    qs = PlayerFeatureVector.objects.all()

    data_list = []
    players = []

    for p in qs:
        interest = json.loads(p.interest_vector)
        feature = [
            p.total_play_time,
            p.login_frequency,
            p.consume_amount,
            p.battle_count,
            p.win_rate,
            p.social_interaction
        ] + interest
        data_list.append(feature)
        players.append(p)

    X = np.array(data_list)

    # 2. 运行 KMeans
    model = KMeans(n_clusters=n_clusters, random_state=42)
    labels = model.fit_predict(X)

    # 3. 保存聚类结果
    for player, label in zip(players, labels):
        player.cluster_label = int(label)
        player.save()

    return labels
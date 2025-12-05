from django.urls import path
from .views import cluster_distribution, player_profile, ClusterResultView, get_cluster_results

urlpatterns = [
    path('cluster/distribution', cluster_distribution),
    path('player/<int:player_id>', player_profile),
    path('results', ClusterResultView.as_view()),  # ← 新增
]
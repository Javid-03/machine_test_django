from django.urls import path
from .views import add_airport, search_last_node, stats_view

urlpatterns = [
    path('add-airport/', add_airport, name='add_airport'),
    path('search-last-node/', search_last_node, name='search_last_node'),
    path('stats/', stats_view, name='stats'),
]

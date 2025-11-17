
from django.urls import path
from search import views

app_name="search"

# from books import views

urlpatterns = [
    path('search', views.SearchView.as_view(), name='search'),
    ]
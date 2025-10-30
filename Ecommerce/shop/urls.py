
from django.urls import path
from shop import views

app_name="shop"

# from books import views

urlpatterns = [
    path('', views.Categories.as_view(), name='Categories'),
    path('product/<int:i>', views.Product.as_view(), name="product")
    ]
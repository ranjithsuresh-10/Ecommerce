from django.urls import path
from cart import views

app_name="cart"

# from books import views

urlpatterns = [
    path('addtocart/<int:i>',views.Addtocart.as_view(),name="addtocart"),
    path('cartview', views.CartView.as_view(), name="cartview"),
    path('minus/<int:i>', views.Minus.as_view(), name="minus"),
    path('delete/<int:i>', views.Delete.as_view(), name="delete"),
    path('checkout',views.CheckOut.as_view(),name='checkout'),
    path('payment_success/<i>',views.Payment_success.as_view(),name='payment_success'),
    path('yourorders',views.YourOrders.as_view(),name="orders")
    ]
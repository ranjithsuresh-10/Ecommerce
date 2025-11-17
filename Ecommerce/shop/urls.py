
from django.urls import path
from shop import views

app_name="shop"

# from books import views

urlpatterns = [
    path('', views.Categories.as_view(), name='Categories'),
    path('product/<int:i>', views.ProductView.as_view(), name="product"),
    path('detail/<int:i>/', views.ProductDetailView.as_view(), name='detail'),
    path('register', views.Register.as_view(), name='register'),
    path('login', views.Login.as_view(), name='login'),
    path('logout', views.Logout.as_view(), name='logout'),
    path('addcategories', views.AddCategory.as_view(), name='addcategories'),
    path('addproduct', views.AddProduct.as_view(), name='addproduct'),
    path('addstock/<int:i>', views.Addstock.as_view(), name='addstock'),


]
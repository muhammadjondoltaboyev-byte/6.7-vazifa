from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('category/<int:category_id>/', views.books_by_category, name='books_by_category'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
]
from django.shortcuts import render, get_object_or_404
from .models import Category, Product


def home(request):
    categories = Category.objects.all()
    products = Product.objects.all()
    return render(request, 'product/home.html', {'categories': categories, 'products': products})


def books_by_category(request, category_id):
    categories = Category.objects.all()
    books = Product.objects.filter(category_id= category_id)
    context = {
        "products": books,
        "categories": categories
    }
    return render(request, "product/home.html", context)




def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'product/product_detail.html', {'product': product})
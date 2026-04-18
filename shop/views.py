from itertools import product

from django.shortcuts import render
from .models import Product

def catalog(request):
    # Достаем все товары из базы данных
    items = Product.objects.all()
    # Отправляем их в шаблон под именем 'products'
    return render(request, 'shop/catalog.html', {'products': product})
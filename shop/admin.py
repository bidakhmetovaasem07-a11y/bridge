from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # Какие колонки показывать в общем списке
    list_display = ('title', 'price', 'id')
    # По каким полям можно искать (появится строка поиска)
    search_fields = ('title', 'description')
    # Фильтр справа (удобно, если товаров будет много)
    list_filter = ('price',)
    # Возможность редактировать цену прямо из списка, не заходя внутрь товара
    list_editable = ('price',)

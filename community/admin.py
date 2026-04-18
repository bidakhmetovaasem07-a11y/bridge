from django.contrib import admin
from .models import Post, Comment


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('author', 'created_at', 'has_image')
    list_filter = ('created_at', 'author')

    # Маленькая фишка: показывать, есть ли в посте картинка
    def has_image(self, obj):
        return bool(obj.image)

    has_image.short_description = 'Фото'
    has_image.boolean = True
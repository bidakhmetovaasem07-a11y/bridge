from django.contrib import admin
from django.conf import settings
from django.template.context_processors import static
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Подключаем магазин и соцсеть (которые мы создали раньше)
    path('shop/', include('shop.urls')),
    path('community/', include('community.urls')),

    # ПОДКЛЮЧАЕМ ТВОЁ ГЛАВНОЕ ПРИЛОЖЕНИЕ
    # Теперь ошибка "No module named main.urls" исчезнет, так как мы пишем bridge_app
    path('', include('bridge_app.urls')),

    path('accounts/', include('django.contrib.auth.urls')),
]

admin.site.site_header = "Панель управления STEM BRIDGE"
admin.site.site_title = "Админка STEM BRIDGE"
admin.site.index_title = "Добро пожаловать в управление платформой"
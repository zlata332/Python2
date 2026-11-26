from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('', include('tour.urls')),
    path('', include('finance.urls')),
    path('', include('user.urls')),
    path('captcha/', include('captcha.urls')),
    path('', include('parser_app.urls')),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
urlpatterns += static(settings.STATIC_URL, ddocument_root=settings.STATIC_URL)
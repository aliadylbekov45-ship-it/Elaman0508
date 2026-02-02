from django.contrib import admin
from django.urls import path, include
# Spectacular китепканасынан керектүү View'ларды чакырабыз
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('api.urls')),  # Сиздин негизги сайттын жолу

    # Swagger үчүн жолдор:
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    # Бул негизги Swagger UI барагы болот:
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]
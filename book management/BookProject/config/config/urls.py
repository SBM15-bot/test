from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('books/', include('books.urls')),
    path('api/', include('api_urls')),
    path('', RedirectView.as_view(url='books/')),
]

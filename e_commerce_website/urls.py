"""
URL configuration for e_commerce_website project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from e_commerce_app import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('home/<str:username>/', views.home, name='home'),
    path('add-to-cart/<str:username>/<int:id>/', views.cart, name='add_to_cart'),
    path('view-cart/<str:username>/', views.view_Cart, name='view_Cart'),
    path('remove-product/<str:username>/<int:id>/',views.remove_product, name='remove_product'),
    path('buy-product/<str:username>/<int:id>/', views.order_product, name='buy_product'),
    ]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

"""
URL configuration for KhalsaThreads project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from turban import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/',views.login,name = 'login'),
    path('register/',views.register,name = 'register'),
    path('',views.index,name = 'index'),
    path('turban_cloth/',views.turban_cloth,name = 'turban_cloth'),
    path('order_form/',views.order_form,name = 'order_form'),
    path('order_form2/',views.order_form2,name = 'order_form2'),
    path('my_orders/',views.my_orders,name = 'my_orders'),
    # path('my_orders2/',views.my_orders2,name = 'my_orders2'),
    path('accessories/',views.accessories,name = 'accessories'),
    path('admins/',views.admin_login,name = 'admins'),
    path('admin_orders/',views.admin_orders,name = 'admin_orders'),
    path('about/',views.about,name = 'about'),
    path('otp/',views.otp,name = 'otp'),
    path('send_otp/',views.send_otp,name = 'send_otp'),
    path('verify/',views.verify,name = 'verify'),
    path('generate_otp/',views.generate_otp,name = 'generate_otp'),


]

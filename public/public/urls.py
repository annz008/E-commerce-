"""
URL configuration for public project.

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
from myapp import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/', views.home,),
    path('profile/',views.myprofile),
    path('orders/',views.orders),
    path('track/',views.track),
    path('wish/',views.wish),
    path('ret/',views.ret),
    path('setting/',views.setting),
    path('change/',views.change),
    path('log/',views.log),
    path('loginpage/',views.loginpage),
    path('pro/',views.pro),
    path('cat/',views.cat),
    path('tshirt/',views.tshirt),
    path('shirt/',views.shirt),
    path('jeans/',views.jeans),
    path('shoe/',views.shoe),
    path('phone/',views.phone),
    path('lap/',views.lap),
    path('head/',views.head),
    path('wh/',views.wh),
    path('b/',views.b),
    path('smart/',views.smart),
    path('camera/',views.camera),
    path('game/',views.game),
    path('shop/',views.shop),
    path('dis/',views.dis),
    path('buy/', views.buy,),
    path('place/', views.place,),
    path('feed/',views.feed),
    path('feedback/<int:product_id>/', views.feedback, name='feedback'),    
    path('details/<int:product_id>/', views.details, name='details'),
    path('send/',views.send),
    path('search/', views.search,),


    path('', views.Login_view,), 
    path('registration/',views.registration),
    path('customer-home/', views.customer_home,),
    path('manager-home/', views.manager_home,),

    path('cart/', views.cart,),
    path('cart/add/', views.add_to_cart,),
    path('cart/remove/<int:product_id>/', views.remove_from_cart,),
    path('cart/decrease/<int:product_id>/', views.decrease_cart_qty,),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

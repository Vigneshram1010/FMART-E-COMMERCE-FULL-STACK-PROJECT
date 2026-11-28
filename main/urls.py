from django.urls import path, URLPattern
from django.views.generic import TemplateView

from main import views

app_name = 'main'

urlpatterns: list[URLPattern] = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('delivery/', views.delivery, name='delivery'),
    path('contact/', views.contact, name='contact'),
    path('store-information/', TemplateView.as_view(
        template_name='main/store_information.html',
    ), name='store_information'),
]
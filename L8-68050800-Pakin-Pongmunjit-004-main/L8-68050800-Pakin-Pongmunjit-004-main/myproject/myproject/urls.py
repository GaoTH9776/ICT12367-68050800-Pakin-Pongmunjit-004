from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),                     # หน้าแรก (พนักงาน)
    path('form/', views.population_form, name='form'),     # หน้าประชากร
    path('contact/', views.contact_page, name='contact'),  # หน้าติดต่อเรา
]
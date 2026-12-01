# Пути на страницу сайта
from django.urls import path
from .views import *

urlpatterns = [
    path('', MainPageView.as_view(), name='main'),
    path('doctors/', DoctorListView.as_view(), name='doctors'),
    path('doctor/<int:pk>/', DoctorDetailView.as_view(), name='doctor'),
    path('services/', ServiceListView.as_view(), name='services'),
    path('category/<int:pk>/', ServiceByCategoryView.as_view(), name='category'),
    path('appointment/', appointment_view, name='appointment'),
    path('results/', results_view, name='results'),
    path('reviews/', reviews_view, name='reviews')
]

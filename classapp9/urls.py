from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='home'),
    path('result/<str:name>/', views.student_result, name='result'),
]

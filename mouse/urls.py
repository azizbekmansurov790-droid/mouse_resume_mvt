from django.urls import path
from .views import index, article, about, contact, details

urlpatterns = [
    path('', index, name='index'),
    path('article/', article, name='article'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('blog/<int:pk>/', details, name='blog_detail'),
    # Bu qatorni qo'shing
]
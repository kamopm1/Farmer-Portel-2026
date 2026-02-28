from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('terms/', views.terms, name='terms'),
    path('contact/', views.contact, name='contact'),
    path('list/', views.list, name='list'),
    path('about/', views.about, name='about'),
    path('product/', views.products, name='product'),
    path('creator/', views.creator, name='creator'),
    path('subscribe/', views.subscribe_newsletter, name='subscribe'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('book-now/<int:product_id>/', views.book_now, name='book_now'),
    path("market-api/", views.market_price_api, name="market_api"),
]


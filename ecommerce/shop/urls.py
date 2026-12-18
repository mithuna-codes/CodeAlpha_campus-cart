from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
urlpatterns = [
 path("", views.home, name="home"),
 path("accounts/login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
 path("accounts/logout/", auth_views.LogoutView.as_view(), name="logout"),
 path("signup/", views.signup, name="signup"),
 path("product/<int:pk>/", views.product_detail, name="product_detail"),
 path("cart/", views.cart, name="cart"),
 path("cart/add/<int:pk>/", views.add_to_cart, name="add_to_cart"),
 path("cart/remove/<int:pk>/", views.remove_from_cart, name="remove_from_cart"),
 path("checkout/", views.checkout, name="checkout"),
 path("orders/", views.orders, name="orders"),
]

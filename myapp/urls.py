from django.urls import path
from . import views

urlpatterns=[
    path("", views.login_view, name="login"),
    path("login/", views.login_view),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),
    path("welcome/", views.welcome, name="welcome"),
    path("home/", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("products/", views.products, name="products"),
    path("products/<slug:slug>/", views.product_detail, name="product-detail"),
    path("contact/", views.contact, name="contact"),
    path("students/", views.student, name="students"),
    path("student/", views.student, name="student"),
]
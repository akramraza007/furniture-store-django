from django.urls import path
from . import views

urlpatterns = [
    path("", views.welcome, name="welcome"),
    path("welcome/", views.welcome, name="welcome_page"),
    path("mainpage/", views.mainpage, name="mainpage"),
    path("shop/", views.mainpage, name="shop"),

    path("loged/", views.loged, name="loged"),
    path("signup/", views.signup, name="signup"),
    path("login/", views.login, name="login"),
    path("sign/", views.signup, name="sign"),
    path("log/", views.login, name="log"),
    path("logout/", views.logout, name="logout"),

    path("contact/", views.contact, name="contact"),
    path("cont/", views.cont, name="cont"),

    # Customer and contact management pages are restricted to staff users.
    path("show/", views.show, name="show"),
    path("edit/<int:id>/", views.edit, name="edit"),
    path("encode/<int:id>/", views.encode, name="encode"),
    path("del/<int:id>/", views.dele, name="dele"),

    path("showcont/", views.showcont, name="showcont"),
    path("editcont/<int:id>/", views.editcont, name="editcont"),
    path("cncode/<int:id>/", views.cncode, name="cncode"),
    path("dele/<int:id>/", views.delec, name="delec"),
]

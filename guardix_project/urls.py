from django.contrib import admin
from django.urls import path, include
from dashboard import views as dashboard_views

urlpatterns = [

    path(
        'admin/',
        admin.site.urls
    ),

    path(
        '',
        dashboard_views.home,
        name='home'
    ),

    path(
        '',
        include('dashboard.urls')
    ),

    path(
        '',
        include('accounts.urls')
    ),

    path(
        '',
        include('exams.urls')
    ),

    path(
        '',
        include('monitoring.urls')
    ),

]
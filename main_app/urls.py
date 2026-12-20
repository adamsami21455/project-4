# from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("signup/", views.signup),
    path("dashboard/", views.dashboard),
    path("builds/", views.pc_build_list, name="pc_build_list"),
    path("builds/create/", views.pc_build_create, name="pc_build_create"),
    path("builds/<int:id>/", views.pc_build_details, name="pc_build_details"),
    path("builds/<int:id>/edit/", views.pc_build_update, name="pc_build_update"),
    path("builds/<int:id>/delete/", views.pc_build_delete, name="pc_build_delete"),
    path("components/", views.component_list, name="component_list"),
    path("components/create/", views.component_create, name="component_create"),
    path("components/<int:id>/edit/",views.component_update,name="component_update"),
    path('builds/<int:id>/components/',views.component_select,name='component_select'),
    path('builds/<int:id>/components/<int:component_id>/add/',views.add_component,name='add_component'),
    path("components/<int:id>/delete/", views.component_delete, name="component_delete"),
    path('builds/<int:id>/components/<int:component_id>/remove/',views.remove_component,name='remove_component'),
    
    ]
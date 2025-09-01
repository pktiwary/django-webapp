from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('', views.home, name='home'),
    path('create-note/', views.create_note, name='create_note'),
    path('delete-note/<int:note_id>/', views.delete_note, name='delete_note'),
    path('edit-note/<int:note_id>/', views.edit_note, name='edit_note'),
    path('logout/', views.logout_view, name='logout'),
]

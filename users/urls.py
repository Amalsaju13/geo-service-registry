from django.urls import path
from . import views

urlpatterns = [
    path('users', views.create_user),
    path('users/all', views.get_users),
    # path('users/<int:id>', views.update_user),
    # path('users/<int:id>', views.delete_user),
    path('users/<int:id>', views.user_detail),
    path('search', views.search_users),
]
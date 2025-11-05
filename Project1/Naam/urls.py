from django.urls import path
from Naam import views

urlpatterns = [
   path('', views.listing, name='listing'),
   path('creation/', views.creation, name='creation'),
   path('<int:id>/delete', views.delete, name='delete'),
   path('<int:id>/edit', views.edit, name='edit'),
]
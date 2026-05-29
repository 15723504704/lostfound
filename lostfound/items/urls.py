from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('item/<int:pk>/', views.item_detail, name='item_detail'),
    path('publish/lost/', views.publish_lost, name='publish_lost'),
    path('publish/found/', views.publish_found, name='publish_found'),
    path('item/<int:pk>/edit/', views.edit_item, name='edit_item'),
    path('item/<int:pk>/delete/', views.delete_item, name='delete_item'),
    path('item/<int:pk>/claim/', views.claim_item, name='claim_item'),
    path('claim/<int:pk>/approve/', views.approve_claim, name='approve_claim'),
    path('claim/<int:pk>/reject/', views.reject_claim, name='reject_claim'),
    path('item/<int:pk>/complete/', views.complete_item, name='complete_item'),
    path('item/<int:pk>/comment/', views.add_comment, name='add_comment'),
    path('my/publish/', views.my_publish, name='my_publish'),
    path('my/claims/', views.my_claims, name='my_claims'),
]

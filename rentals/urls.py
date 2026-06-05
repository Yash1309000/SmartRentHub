from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('login/', views.login_page, name='login'),

    path('logout/', views.logout_page, name='logout'),

    path('register/', views.register_page, name='register'),

    path('add/', views.add_listing, name='add_listing'),

    path('details/<int:id>/', views.product_details, name='details'),

    path('delete/<int:id>/', views.delete_listing, name='delete'),

    path('edit/<int:id>/', views.edit_listing, name='edit'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('favorite/<int:id>/', views.toggle_favorite, name='favorite'),

    path('favorites/', views.favorites, name='favorites'),

    path('rent/<int:id>/', views.rent_now, name='rent_now'),

    path('my-requests/', views.my_requests, name='my_requests'),

    path('owner-requests/', views.owner_requests, name='owner_requests'),

    path(
        'approve-request/<int:id>/',
        views.approve_request,
        name='approve_request'
    ),

    path(
        'reject-request/<int:id>/',
        views.reject_request,
        name='reject_request'
    ),
    path(
    'cancel-request/<int:id>/',
    views.cancel_request,
    name='cancel_request'
),

path(
    'review/<int:id>/',
    views.add_review,
    name='add_review'
),
]
from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),
    
    # Book URLs
    path('books/', views.book_index, name='book-index'),
    path('books/<int:book_id>/', views.book_detail, name='book-detail'),
    path('books/create/', views.book_create, name='book-create'),
    path('books/<int:book_id>/update/', views.book_update, name='book-update'),
    path('books/<int:book_id>/delete/', views.book_delete, name='book-delete'),
    
    # Review URLs
    path('books/<int:book_id>/reviews/create/', views.review_create, name='review-create'),
    path('books/<int:book_id>/reviews/<int:review_id>/update/', views.review_update, name='review-update'),
    path('books/<int:book_id>/reviews/<int:review_id>/delete/', views.review_delete, name='review-delete'),
    
    # Authentication
    path('signup/', views.signup, name='signup'),
]


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import Book, Review



def home(request):
    """Home page view"""
    return render(request, 'home.html')


@login_required
def book_index(request):
    """Display all books for the logged-in user"""
    books = Book.objects.filter(user=request.user)
    return render(request, 'books/index.html', {'books': books})


@login_required
def book_detail(request, book_id):
    """Display details of a specific book"""
    book = get_object_or_404(Book, id=book_id, user=request.user)
    return render(request, 'books/detail.html', {'book': book})


@login_required
def book_create(request):
    """Create a new book"""
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        genre = request.POST.get('genre')
        publication_year = request.POST.get('publication_year')
        description = request.POST.get('description')
        
        Book.objects.create(
            title=title,
            author=author,
            genre=genre,
            publication_year=publication_year,
            description=description,
            user=request.user
        )
        return redirect('book-index')
    
    return render(request, 'books/book_form.html')


@login_required
def book_update(request, book_id):
    """Update an existing book"""
    book = get_object_or_404(Book, id=book_id, user=request.user)
    
    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.genre = request.POST.get('genre')
        book.publication_year = request.POST.get('publication_year')
        book.description = request.POST.get('description')
        book.save()
        return redirect('book-detail', book_id=book.id)
    
    return render(request, 'books/book_form.html', {'book': book})


@login_required
def book_delete(request, book_id):
    """Delete a book"""
    book = get_object_or_404(Book, id=book_id, user=request.user)
    
    if request.method == 'POST':
        book.delete()
        return redirect('book-index')
    
    return render(request, 'books/book_confirm_delete.html', {'book': book})


@login_required
def review_create(request, book_id):
    """Create a new review for a book"""
    book = get_object_or_404(Book, id=book_id)
    
    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')
        
        Review.objects.create(
            book=book,
            user=request.user,
            rating=rating,
            comment=comment
        )
        return redirect('book-detail', book_id=book.id)
    
    return redirect('book-detail', book_id=book.id)


@login_required
def review_update(request, book_id, review_id):
    """Update an existing review"""
    review = get_object_or_404(Review, id=review_id, user=request.user, book_id=book_id)
    
    if request.method == 'POST':
        review.rating = request.POST.get('rating')
        review.comment = request.POST.get('comment')
        review.save()
        return redirect('book-detail', book_id=book_id)
    
    return render(request, 'reviews/review_form.html', {'review': review})


@login_required
def review_delete(request, book_id, review_id):
    """Delete a review"""
    review = get_object_or_404(Review, id=review_id, user=request.user, book_id=book_id)
    
    if request.method == 'POST':
        review.delete()
        return redirect('book-detail', book_id=book_id)
    
    return render(request, 'reviews/review_confirm_delete.html', {'review': review})


def signup(request):
    """User signup view"""
    error = None
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('book-index')
        else:
            error = 'Invalid signup details. Please try again.'
    
    return render(request, 'registration/signup.html', {'error': error})

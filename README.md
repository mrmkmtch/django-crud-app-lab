# Django CRUD App Lab

A full-stack Django web application demonstrating CRUD (Create, Read, Update, Delete) operations with user authentication and book review functionality.

## Features

- **User Authentication**: Sign up, login, and logout functionality
- **Book Management**: 
  - Create new books with details (title, author, genre, publication year, description)
  - View all your books in a personalized library
  - Update book information
  - Delete books from your collection
- **Review System**: 
  - Add reviews to books with ratings (1-5 stars) and comments
  - View all reviews for a specific book
  - Edit and delete your own reviews
- **User-Specific Content**: Each user only sees and manages their own books and reviews

## Technologies Used

- **Backend**: Django 6.0.1
- **Database**: SQLite (development)
- **Python**: 3.13
- **Frontend**: Django Templates, HTML, CSS

## Project Structure

```
djangocrudapplab/
├── db.sqlite3                    # SQLite database
├── manage.py                     # Django management script
├── djangocrudapplab/             # Project configuration
│   ├── settings.py               # Django settings
│   ├── urls.py                   # Main URL configuration
│   └── wsgi.py                   # WSGI configuration
└── my_app/                       # Main application
    ├── models.py                 # Book and Review models
    ├── views.py                  # Application views
    ├── urls.py                   # App URL routing
    ├── admin.py                  # Admin configuration
    ├── migrations/               # Database migrations
    └── templates/                # HTML templates
        ├── base.html             # Base template
        ├── home.html             # Home page
        ├── books/                # Book templates
        │   ├── index.html
        │   ├── detail.html
        │   ├── book_form.html
        │   └── book_confirm_delete.html
        ├── reviews/              # Review templates
        │   ├── review_form.html
        │   └── review_confirm_delete.html
        └── registration/         # Auth templates
            ├── login.html
            └── signup.html
```

## Installation

### Prerequisites

- Python 3.13 or higher
- pip (Python package manager)
- pipenv (optional, for dependency management)

### Setup Steps

1. **Clone the repository**:
   ```bash
   cd django-crud-app-lab
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On macOS/Linux
   # or
   .venv\Scripts\activate     # On Windows
   ```

3. **Install dependencies**:
   ```bash
   pip install django psycopg2-binary
   ```
   
   Or if using pipenv:
   ```bash
   pipenv install
   pipenv shell
   ```

4. **Navigate to the project directory**:
   ```bash
   cd djangocrudapplab
   ```

5. **Apply database migrations**:
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser (optional, for admin access)**:
   ```bash
   python manage.py createsuperuser
   ```

## Running the Application

1. **Start the development server**:
   ```bash
   python manage.py runserver
   ```

2. **Access the application**:
   - Open your browser and navigate to: `http://127.0.0.1:8000/`
   - Admin interface: `http://127.0.0.1:8000/admin/`

3. **Stop the server**:
   - Press `CTRL+C` in the terminal

## Usage

1. **Sign Up**: Create a new user account on the signup page
2. **Login**: Access your account using your credentials
3. **Add Books**: Navigate to the books page and add books to your library
4. **View Books**: Browse your collection of books
5. **Add Reviews**: Click on a book to view details and add reviews with ratings
6. **Edit/Delete**: Update or remove books and reviews as needed
7. **Logout**: Sign out when you're done

## Database Models

### Book Model
- `title`: CharField (max 200 characters)
- `author`: CharField (max 100 characters)
- `description`: TextField (max 500 characters)
- `publication_year`: IntegerField
- `genre`: CharField (max 100 characters)
- `user`: ForeignKey to User (one-to-many relationship)

### Review Model
- `book`: ForeignKey to Book (one-to-many relationship)
- `user`: ForeignKey to User (one-to-many relationship)
- `rating`: IntegerField (1-5 stars)
- `comment`: TextField (max 500 characters)
- `created_at`: DateTimeField (auto-generated)

## Development Notes

- The application uses Django's built-in authentication system
- Each user's books and reviews are isolated (users can only see their own content)
- The SQLite database is used for development purposes
- Login is required for all book and review operations

## Future Enhancements

- Add search and filter functionality for books
- Implement book cover image uploads
- Add pagination for book lists
- Create a public book discovery feature
- Add book recommendations based on user preferences
- Implement email verification for new users

## License

This project is for educational purposes.

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

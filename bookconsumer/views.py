from django.shortcuts import render

# Create your views here.
# bookconsumer/views.py
import requests
from django.shortcuts import render, redirect

API_URL = 'http://127.0.0.1:5000/books/'

def index(request):
    error = None
    books = []
    try:
        resp = requests.get(API_URL, timeout=5)
        resp.raise_for_status()
        books = resp.json()
    except Exception as e:
        error = f"Could not fetch books from Flask API: {e}"
    return render(request, 'books_list.html', {'books': books, 'error': error})

def add_book(request):
    error = None
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        author = request.POST.get('author', '').strip()
        price = request.POST.get('price', '').strip()
        payload = {'title': title, 'author': author, 'price': price}
        try:
            resp = requests.post(API_URL, json=payload, timeout=5)
            resp.raise_for_status()
            return redirect('index')
        except Exception as e:
            error = f"Failed to add book: {e}"
    return render(request, 'add_book.html', {'error': error})

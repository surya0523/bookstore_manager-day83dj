# books/views.py
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q
from .models import Book

# Custom Mixin to check for admin users
class AdminRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_superuser

# 1. ListView: List all books, with search, pagination, and ordering
class BookListView(ListView):
    model = Book
    template_name = 'books/book_list.html'
    context_object_name = 'books'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Ordering
        order_by = self.request.GET.get('order_by', 'title')
        queryset = queryset.order_by(order_by)
        
        # Search
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(Q(title__icontains=query) | Q(author__icontains=query))
            
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Add search query and order_by to context for pagination links
        context['query'] = self.request.GET.get('q', '')
        context['order_by'] = self.request.GET.get('order_by', 'title')
        return context

# 2. DetailView: View a single book's details
class BookDetailView(DetailView):
    model = Book
    template_name = 'books/book_detail.html'
    context_object_name = 'book'

    # Custom get_context_data to show discounted price
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        book = self.get_object()
        context['final_price'] = book.discounted_price()
        return context

# 3. Add, Edit, Delete views (Admin Only)
class BookCreateView(AdminRequiredMixin, CreateView):
    model = Book
    template_name = 'books/book_form.html'
    fields = ['title', 'author', 'description', 'price', 'discount_percentage']
    success_url = reverse_lazy('book_list')

class BookUpdateView(AdminRequiredMixin, UpdateView):
    model = Book
    template_name = 'books/book_form.html'
    fields = ['title', 'author', 'description', 'price', 'discount_percentage']
    success_url = reverse_lazy('book_list')

class BookDeleteView(AdminRequiredMixin, DeleteView):
    model = Book
    template_name = 'books/book_confirm_delete.html'
    success_url = reverse_lazy('book_list')
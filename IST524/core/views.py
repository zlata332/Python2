
from django.shortcuts import render, get_object_or_404
from django.db.models import F
from . import models

from django.views.generic import (
    ListView,
    DetailView,
    TemplateView,
    CreateView,
    UpdateView,
    DeleteView,
    FormView
)

# def book_list_view(request):
#     books = models.Book.objects.all()

#     return render(request, 'book_list.html', {
#         'books': books
#     })


class BookListView(ListView):
    model = models.Book
    template_name = 'book_list.html'
    context_object_name = 'books'



# def book_detail_view(request, pk):
#     book = get_object_or_404(models.Book, pk=pk)

#     # Проверяем, является ли пользователь администратором
#     if not request.user.is_staff:

#         # Создаём уникальный ключ для каждой книги
#         session_key = f'viewed_book_{book.pk}'

#         # Проверяем, смотрел ли пользователь эту книгу
#         if not request.session.get(session_key):

#             # Увеличиваем просмотры
#             models.Book.objects.filter(pk=pk).update(
#                 views=F('views') + 1
#             )

#             # Запоминаем просмотр в сессии
#             request.session[session_key] = True

#             book.refresh_from_db()

#     return render(request, 'book_detail.html', {
#         'book': book
#     })


class BookDetailView(DetailView):
    model = models.Book
    template_name = 'book_detail.html'
    context_object_name = 'book'

    def get_object(self, queryset=None):
        book = super().get_object(queryset)

  
        if not self.request.user.is_staff:


            session_key = f'viewed_book_{book.pk}'

  
            if not self.request.session.get(session_key):

       
                models.Book.objects.filter(pk=book.pk).update(
                    views=F('views') + 1
                )

           
                self.request.session[session_key] = True

                book.refresh_from_db()

        return book


# def about_me_view(request):
#     return render(request, 'about_me.html')

class AboutMeView(TemplateView):
    template_name = 'about_me.html'

# def contacts_view(request):
#     return render(request, 'contacts.html')

class ContactsView(TemplateView):
    template_name = 'contacts.html'
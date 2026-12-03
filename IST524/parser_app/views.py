
from django.shortcuts import render
from django.views import generic
from django.http import HttpResponse
from . import models, forms
from django.views.generic import (
    ListView,
    DetailView,
    TemplateView,
    CreateView,
    UpdateView,
    DeleteView,
    FormView
)

class RawgListView(generic.ListView):
    template_name = 'parser/rawg_list.html'
    context_object_name = 'rawg'
    model = models.RawgModel

    def get_queryset(self):
        return self.model.objects.all().order_by('-id')


class RawgFormView(generic.FormView):
    template_name = 'parser/rawg_form.html'
    form_class = forms.ParserForm

    def form_valid(self, form):
        try:
            count = form.parser_data()

            return HttpResponse(
                f'Парсинг завершён! Добавлено игр: {count}'
            )

        except Exception as error:
            return HttpResponse(
                f'Ошибка парсинга: {error}',
                status=500
            )

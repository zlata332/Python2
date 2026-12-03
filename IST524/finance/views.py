
from django.shortcuts import render, redirect, get_object_or_404
from finance.forms import FinanceForm
from finance.models import Finance
from django.http import HttpResponse
from django.core.paginator import Paginator
from django.urls import reverse_lazy

from django.views.generic import (
    ListView,
    DetailView,
    TemplateView,
    CreateView,
    UpdateView,
    DeleteView,
    FormView
)

# def created_finance_view(request):
#     if request.method == "POST":
#         form = FinanceForm(request.POST)

#         if form.is_valid():
#             form.save()
#             return redirect('/finance_list/')
#     else:
#         form = FinanceForm()

#     return render(request, 'finance/create_finance.html', {
#         'form': form
#     })

class CreatedFinanceView(CreateView):
    model = Finance
    form_class = FinanceForm
    template_name = 'finance/create_finance.html'
    success_url = reverse_lazy('finance_list')

# def read_finance_view(request):
#     finance = Finance.objects.all().order_by("-id")

#     paginator = Paginator(finance, 2)

#     page_number = request.GET.get('page')

#     page_obj = paginator.get_page(page_number)

#     return render(request, 'finance/finance_list.html', {
#         'finance': page_obj,
#         'page_obj': page_obj
#     })

class ReadFinanceView(ListView):
    model = Finance
    template_name = 'finance/finance_list.html'
    context_object_name = 'finance'
    ordering = ['-id']
    paginate_by = 2


# def update_finance_view(request, id):
#     finance_id = get_object_or_404(Finance, id=id)

#     if request.method == "POST":
#         form = FinanceForm(request.POST, instance=finance_id)

#         if form.is_valid():
#             form.save()
#             return redirect('/finance_list/')
#     else:
#         form = FinanceForm(instance=finance_id)

#     return render(request, 'finance/update_finance.html', {
#         'form': form,
#         'finance_id': finance_id
#     })

class UpdateFinanceView(UpdateView):
    model = Finance
    form_class = FinanceForm
    template_name = 'finance/update_finance.html'
    context_object_name = 'finance_id'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('finance_list')


# def delete_finance_view(request, id):
#     finance_id = get_object_or_404(Finance, id=id)

#     finance_id.delete()

#     return HttpResponse('<h1>Вы успешно удалили операцию!</h1>')
class DeleteFinanceView(DeleteView):
    model = Finance
    template_name = 'finance/delete_finance.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('finance_list')
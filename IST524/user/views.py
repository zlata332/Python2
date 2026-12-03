
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import (
    ListView,
    DetailView,
    TemplateView,
    CreateView,
    UpdateView,
    DeleteView,
    FormView
)
from .models import Profile
from .forms import RegisterCaptchaForm
from django.views import View


# def register_view(request):
#     if request.method == "POST":

#         captcha_form = RegisterCaptchaForm(request.POST)

#         if not captcha_form.is_valid():
#             return render(request, 'users/register.html', {
#                 'error': 'Неправильная CAPTCHA!',
#                 'captcha_form': captcha_form
#             })

#         username = request.POST.get('username')
#         first_name = request.POST.get('first_name')
#         last_name = request.POST.get('last_name')
#         email = request.POST.get('email')
#         phone = request.POST.get('phone')
#         birth_date = request.POST.get('birth_date')
#         password1 = request.POST.get('password1')
#         password2 = request.POST.get('password2')

#         if password1 != password2:
#             return render(request, 'users/register.html', {
#                 'error': 'Пароли не совпадают!',
#                 'captcha_form': RegisterCaptchaForm()
#             })

#         if User.objects.filter(username=username).exists():
#             return render(request, 'users/register.html', {
#                 'error': 'Такой логин уже существует!',
#                 'captcha_form': RegisterCaptchaForm()
#             })

#         if User.objects.filter(email=email).exists():
#             return render(request, 'users/register.html', {
#                 'error': 'Этот email уже используется!',
#                 'captcha_form': RegisterCaptchaForm()
#             })

#         user = User.objects.create_user(
#             username=username,
#             first_name=first_name,
#             last_name=last_name,
#             email=email,
#             password=password1
#         )

#         Profile.objects.create(
#             user=user,
#             phone=phone,
#             birth_date=birth_date
#         )

#         login(request, user)

#         return redirect('/profile/')

#     captcha_form = RegisterCaptchaForm()

#     return render(request, 'users/register.html', {
#         'captcha_form': captcha_form
#     })

class RegisterView(View):
    def get(self, request):
        return render(request, 'users/register.html', {
            'captcha_form': RegisterCaptchaForm()
        })

    def post(self, request):
        captcha_form = RegisterCaptchaForm(request.POST)

        if not captcha_form.is_valid():
            return render(request, 'users/register.html', {
                'error': 'Неправильная CAPTCHA!',
                'captcha_form': captcha_form
            })

        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        birth_date = request.POST.get('birth_date')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            return render(request, 'users/register.html', {
                'error': 'Пароли не совпадают!',
                'captcha_form': RegisterCaptchaForm()
            })

        if User.objects.filter(username=username).exists():
            return render(request, 'users/register.html', {
                'error': 'Такой логин уже существует!',
                'captcha_form': RegisterCaptchaForm()
            })

        if User.objects.filter(email=email).exists():
            return render(request, 'users/register.html', {
                'error': 'Этот email уже используется!',
                'captcha_form': RegisterCaptchaForm()
            })

        user = User.objects.create_user(
            username=username,
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=password1
        )

        Profile.objects.create(
            user=user,
            phone=phone,
            birth_date=birth_date
        )

        login(request, user)
        return redirect('/profile/')



# def auth_login_view(request):
#     if request.method == "POST":

#         username = request.POST.get('username')
#         password = request.POST.get('password')

#         user = authenticate(
#             request,
#             username=username,
#             password=password
#         )

#         if user is not None:
#             login(request, user)
#             return redirect('/profile/')

#         return render(request, 'users/login.html', {
#             'error': 'Неправильный логин или пароль!'
#         })

#     return render(request, 'users/login.html')


# @login_required(login_url='/login/')
# def auth_logout_view(request):
#     logout(request)
#     return redirect('/login/')


# @login_required(login_url='/login/')
# def profile_view(request):
#     return render(request, 'users/profile.html', {
#         'user': request.user,
#         'profile': request.user.profile
#     })
class AuthLoginView(View):
    def get(self, request):
        return render(request, 'users/login.html')

    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('/profile/')

        return render(request, 'users/login.html', {
            'error': 'Неправильный логин или пароль!'
        })


class AuthLogoutView(LoginRequiredMixin, View):
    login_url = '/login/'

    def get(self, request):
        logout(request)
        return redirect('/login/')


class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = 'users/profile.html'
    login_url = '/login/'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['user'] = self.request.user
        context['profile'] = self.request.user.profile
        return context
# -*- coding: utf-8 -*-
"""Контроллеры (представления) сайта «Мир кофе»."""
from datetime import datetime

from django.http import HttpRequest
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm

from .forms import FeedbackForm, CommentForm, BlogForm
from .models import Blog, Comment


def home(request):
    """Главная страница: карусель и свежие статьи."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/index.html',
        {
            'title': 'Главная',
            'posts': Blog.objects.all()[:3],
            'year': datetime.now().year,
        }
    )


def contact(request):
    """Страница «Контакты»."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/contact.html',
        {
            'title': 'Контакты',
            'message': 'Свяжитесь с нами любым удобным способом.',
            'year': datetime.now().year,
        }
    )


def about(request):
    """Страница «О нас»."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/about.html',
        {
            'title': 'О нас',
            'year': datetime.now().year,
        }
    )


def links(request):
    """Страница «Полезные ресурсы»."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/links.html',
        {
            'title': 'Полезные ресурсы',
            'message': 'Подборка интернет-ресурсов о кофе. Нажмите на логотип, чтобы перейти на сайт.',
            'year': datetime.now().year,
        }
    )


def pool(request):
    """Страница обратной связи: форма отзыва или принятые данные."""
    assert isinstance(request, HttpRequest)
    data = None

    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            fields = form.fields
            rating = dict(fields['rating'].choices)[cd['rating']]
            frequency = dict(fields['frequency'].choices)[cd['frequency']]
            sections = [dict(fields['sections'].choices)[s] for s in cd['sections']]

            data = dict()
            data['name'] = cd['name']
            data['email'] = cd['email'] if cd['email'] else 'не указан'
            data['age'] = cd['age']
            data['rating'] = rating
            data['frequency'] = frequency
            data['sections'] = ', '.join(sections) if sections else 'не выбраны'
            data['subscribe'] = 'да' if cd['subscribe'] else 'нет'
            data['message'] = cd['message']
            form = None          # форма больше не нужна: покажем благодарность
    else:
        form = FeedbackForm()

    return render(
        request,
        'app/pool.html',
        {
            'title': 'Обратная связь',
            'form': form,
            'data': data,
            'year': datetime.now().year,
        }
    )


def registration(request):
    """Страница регистрации пользователя."""
    assert isinstance(request, HttpRequest)

    if request.method == "POST":
        regform = UserCreationForm(request.POST)
        if regform.is_valid():
            reg_f = regform.save(commit=False)
            reg_f.is_staff = False            # вход в админку запрещён
            reg_f.is_active = True
            reg_f.is_superuser = False
            reg_f.date_joined = datetime.now()
            reg_f.last_login = datetime.now()
            reg_f.save()
            return redirect('home')
    else:
        regform = UserCreationForm()

    return render(
        request,
        'app/registration.html',
        {
            'title': 'Регистрация',
            'regform': regform,
            'year': datetime.now().year,
        }
    )


def blog(request):
    """Лента статей блога."""
    assert isinstance(request, HttpRequest)
    posts = Blog.objects.all()
    return render(
        request,
        'app/blog.html',
        {
            'title': 'Блог',
            'posts': posts,
            'year': datetime.now().year,
        }
    )


def blogpost(request, parametr):
    """Страница статьи блога с комментариями."""
    assert isinstance(request, HttpRequest)
    post_1 = get_object_or_404(Blog, id=parametr)
    comments = Comment.objects.filter(post=parametr)

    if request.method == "POST" and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment_f = form.save(commit=False)
            comment_f.author = request.user
            comment_f.date = datetime.now()
            comment_f.post = post_1
            comment_f.save()
            return redirect('blogpost', parametr=post_1.id)
    else:
        form = CommentForm()

    return render(
        request,
        'app/blogpost.html',
        {
            'post_1': post_1,
            'title': post_1.title,
            'comments': comments,
            'form': form,
            'year': datetime.now().year,
        }
    )


def newpost(request):
    """Добавление статьи блога (только администратор)."""
    assert isinstance(request, HttpRequest)

    if not request.user.is_superuser:
        return redirect('home')

    if request.method == "POST":
        blogform = BlogForm(request.POST, request.FILES)
        if blogform.is_valid():
            blog_f = blogform.save(commit=False)
            blog_f.posted = datetime.now()
            blog_f.author = request.user
            blog_f.save()
            return redirect('blog')
    else:
        blogform = BlogForm()

    return render(
        request,
        'app/newpost.html',
        {
            'blogform': blogform,
            'title': 'Добавить статью блога',
            'year': datetime.now().year,
        }
    )


def videopost(request):
    """Страница «Видео»."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/videopost.html',
        {
            'title': 'Видео',
            'year': datetime.now().year,
        }
    )

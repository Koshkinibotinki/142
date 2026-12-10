# -*- coding: utf-8 -*-
from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.utils.translation import gettext_lazy as _

from .models import Blog, Comment


# ---------------------------------------------------------------------------
# Форма входа (русские надписи)
# ---------------------------------------------------------------------------
class BootstrapAuthenticationForm(AuthenticationForm):
    """Форма авторизации в стиле Bootstrap."""
    username = forms.CharField(max_length=254,
                               widget=forms.TextInput({
                                   'class': 'form-control',
                                   'placeholder': 'Логин'}))
    password = forms.CharField(label=_("Пароль"),
                               widget=forms.PasswordInput({
                                   'class': 'form-control',
                                   'placeholder': 'Пароль'}))


# ---------------------------------------------------------------------------
# Форма обратной связи
# ---------------------------------------------------------------------------
RATING_CHOICES = [
    ('5', 'Отлично'),
    ('4', 'Хорошо'),
    ('3', 'Удовлетворительно'),
    ('2', 'Плохо'),
]

FREQUENCY_CHOICES = [
    ('first', 'Зашёл(а) впервые'),
    ('rare', 'Иногда'),
    ('often', 'Часто'),
    ('daily', 'Каждый день'),
]

SECTION_CHOICES = [
    ('history', 'История кофе'),
    ('recipes', 'Способы приготовления'),
    ('links', 'Полезные ресурсы'),
    ('design', 'Оформление сайта'),
]


class FeedbackForm(forms.Form):
    """Форма отзыва о сайте «Мир кофе»."""

    name = forms.CharField(
        label='Ваше имя', min_length=2, max_length=50,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Иван'}))

    email = forms.EmailField(
        label='Ваш e-mail (необязательно)', required=False,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'name@example.com'}))

    age = forms.IntegerField(
        label='Ваш возраст', min_value=10, max_value=120,
        widget=forms.NumberInput(attrs={'class': 'form-control'}))

    rating = forms.ChoiceField(
        label='Как вы оцениваете сайт в целом?', choices=RATING_CHOICES,
        initial='5', widget=forms.RadioSelect())

    frequency = forms.ChoiceField(
        label='Как часто вы посещаете сайт?', choices=FREQUENCY_CHOICES,
        initial='first', widget=forms.Select(attrs={'class': 'form-control'}))

    sections = forms.MultipleChoiceField(
        label='Какие разделы вам понравились?', choices=SECTION_CHOICES,
        required=False, widget=forms.CheckboxSelectMultiple())

    subscribe = forms.BooleanField(
        label='Сообщать мне о новых материалах сайта', required=False)

    message = forms.CharField(
        label='Ваши пожелания и замечания', min_length=10, max_length=1000,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5}))


# ---------------------------------------------------------------------------
# Форма комментария
# ---------------------------------------------------------------------------
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
        labels = {'text': "Комментарий"}
        widgets = {'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 4})}


# ---------------------------------------------------------------------------
# Форма добавления статьи блога (с картинкой)
# ---------------------------------------------------------------------------
class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ('title', 'description', 'content', 'image',)
        labels = {
            'title': "Заголовок",
            'description': "Краткое содержание",
            'content': "Полное содержание",
            'image': "Картинка",
        }
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 10}),
        }

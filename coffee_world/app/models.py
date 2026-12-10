# -*- coding: utf-8 -*-
from datetime import datetime

from django.db import models
from django.contrib import admin
from django.contrib.auth.models import User
from django.urls import reverse


class Blog(models.Model):
    """Статья блога сайта «Мир кофе»."""

    title = models.CharField(
        max_length=100,
        unique_for_date="posted",
        verbose_name="Заголовок")

    description = models.TextField(verbose_name="Краткое содержание")

    content = models.TextField(verbose_name="Полное содержание")

    # значение по умолчанию — текущая дата и время (datetime.now без скобок вызывается при создании записи)
    posted = models.DateTimeField(
        default=datetime.now,
        db_index=True,
        verbose_name="Опубликована")

    # автор статьи: у статьи один автор, у автора — много статей
    author = models.ForeignKey(
        User,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        verbose_name="Автор")

    # картинка статьи (хранится в папке media); по умолчанию — заглушка temp.jpg
    image = models.FileField(
        default='temp.jpg',
        blank=True,
        verbose_name="Путь к картинке")

    def get_absolute_url(self):
        """Ссылка на страницу статьи (маршрут 'blogpost' будет добавлен на следующем занятии)."""
        return reverse("blogpost", args=[str(self.id)])

    def __str__(self):
        return self.title

    class Meta:
        db_table = "Posts"
        ordering = ["-posted"]
        verbose_name = "статья блога"
        verbose_name_plural = "статьи блога"


# регистрация модели в административном разделе
admin.site.register(Blog)


class Comment(models.Model):
    """Комментарий к статье блога."""

    text = models.TextField(verbose_name="Комментарий")

    date = models.DateTimeField(
        default=datetime.now,
        db_index=True,
        verbose_name="Дата комментария")

    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name="Автор комментария")

    post = models.ForeignKey(
        Blog,
        on_delete=models.CASCADE,
        verbose_name="Статья комментария")

    def __str__(self):
        return 'Комментарий %d %s к %s' % (self.id, self.author, self.post)

    class Meta:
        db_table = "Comments"
        ordering = ["-date"]          # новые комментарии — выше
        verbose_name = "Комментарий к статье блога"
        verbose_name_plural = "Комментарии к статьям блога"


admin.site.register(Comment)

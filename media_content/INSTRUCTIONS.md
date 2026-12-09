# Практическое занятие: медиа-контент (картинки в статьях, добавление статей, видео) — сайт «Мир кофе»

## 1. Папка media и настройки
1. Создайте в корне проекта (рядом с manage.py) папку **media** и скопируйте в неё всё из `media/` архива:
   `video1.mp4`, `video2.mp4`, `video1_poster.jpg`, `video2_poster.jpg`, `temp.jpg` (заглушка «нет картинки»).
2. **settings.py** — добавьте в конец (если нет `import os` — добавьте):
   ```python
   import os
   MEDIA_URL = '/media/'
   MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
   ```
3. **urls.py** проекта — импорты и раздача медиа-файлов (работает при DEBUG = True):
   ```python
   from django.conf import settings
   from django.conf.urls.static import static
   urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
   ```
   Если urlpatterns у вас задан списком, допишите `+ static(...)` после закрывающей скобки.

## 2. Поле image в модели Blog
Замените `app\models.py` файлом из архива (содержит Blog с полем `image` и Comment) или добавьте в класс Blog:
```python
image = models.FileField(default='temp.jpg', blank=True, verbose_name="Путь к картинке")
```
Затем миграции: Python → Django Make Migrations → Django Migrate.
(Использован `FileField`, а не `ImageField`: так не нужен пакет Pillow. `blank=True` позволяет добавить статью без картинки.)

## 3. Добавление статей администратором
1. **forms.py** — `from .models import Blog` в начало, класс `BlogForm` в конец (`app/forms_blog_snippet.py`).
2. **views.py** — `from .forms import BlogForm` в импорты; методы `newpost` и `videopost` в конец (`app/views_media_snippet.py`).
   В `newpost` форма создаётся как `BlogForm(request.POST, request.FILES)`; после сохранения — `redirect('blog')`.
   Я добавил проверку `is_superuser`: даже зная адрес страницы, остальные пользователи на неё не попадут.
3. **newpost.html** — скопируйте в `app\templates\app`; в теге формы есть `enctype="multipart/form-data"`.
4. **urls.py** — `path('newpost/', views.newpost, name='newpost'),`
5. **layout.html** — пункт меню только для администратора:
   ```html
   {% if user.is_superuser %}
   <li><a href="{% url 'newpost' %}">Добавить статью</a></li>
   {% endif %}
   ```
6. **blogpost.html** — замените файл на версию из архива: перед текстом выводится картинка статьи
   (если она не заглушка `/media/temp.jpg`).

## 4. Страница «Видео»
1. **views.py** — метод `videopost` (уже в `views_media_snippet.py`).
2. **urls.py** — `path('video/', views.videopost, name='videopost'),`
3. **layout.html** — пункт меню: `<li><a href="{% url 'videopost' %}">Видео</a></li>`
4. **videopost.html** — скопируйте в `app\templates\app`. Два `<video controls>` с постерами; адреса файлов формируются
   через `{% get_media_prefix %}`, поэтому дополнительные настройки шаблонов не нужны.
5. **CSS** — добавьте `app/media_css_additions.css` в конец `site.css`.

Видеоролики: `video1.mp4` «Кофе в турке» (12 с) и `video2.mp4` «Эспрессо» (10 с), 640×360, H.264 — воспроизводятся во всех
браузерах. Это короткие анимации, нарисованные для проекта; при желании замените их своими (mp4, до 1 минуты) под теми же именами
или поправьте имена в `videopost.html`.

## 5. Проверка
1. Запустите сайт, войдите администратором — в меню есть «Добавить статью» (у обычного пользователя пункта нет).
2. «Добавить статью»: заполните заголовок, краткое и полное содержание, выберите картинку → «Опубликовать статью» →
   вы попадаете на страницу блога, новая статья в начале списка.
3. Откройте статью: в начале — загруженная картинка. Добавьте комментарий — он отображается под статьёй.
4. «Видео»: оба ролика отображаются с заставкой и воспроизводятся.

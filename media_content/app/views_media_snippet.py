# ---- app\views.py: в блок импортов ----
from .forms import BlogForm        # форма ввода статьи блога


# ---- app\views.py: в конец файла ----
def newpost(request):
    """Renders the page for adding a new blog post (superuser only)."""
    assert isinstance(request, HttpRequest)

    if not request.user.is_superuser:       # добавлять статьи может только администратор
        return redirect('home')

    if request.method == "POST":            # после отправки формы
        blogform = BlogForm(request.POST, request.FILES)   # request.FILES — для загруженного файла
        if blogform.is_valid():
            blog_f = blogform.save(commit=False)
            blog_f.posted = datetime.now()  # дата публикации
            blog_f.author = request.user    # автор — текущий администратор
            blog_f.save()                   # сохраняем статью и файл картинки
            return redirect('blog')         # переадресация на страницу блога
    else:
        blogform = BlogForm()               # пустая форма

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
    """Renders the video page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/videopost.html',
        {
            'title': 'Видео',
            'year': datetime.now().year,
        }
    )

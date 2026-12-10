from datetime import datetime


def year(request):
    """Текущий год для подвала сайта на всех страницах."""
    return {'year': datetime.now().year}

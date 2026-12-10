# -*- coding: utf-8 -*-
import io
import shutil
import tempfile

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Blog, Comment

TEMP_MEDIA = tempfile.mkdtemp()


@override_settings(MEDIA_ROOT=TEMP_MEDIA)
class SiteTests(TestCase):

    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(TEMP_MEDIA, ignore_errors=True)

    def setUp(self):
        self.admin = User.objects.create_superuser('admin', 'a@a.ru', 'Adm1n-pass-2026')
        self.user = User.objects.create_user('tester', password='Test-pass-2026')
        self.post = Blog.objects.create(title='Тест', description='Кратко', content='Полный\nтекст')

    def test_public_pages_open(self):
        for name in ('home', 'about', 'contact', 'links', 'pool', 'blog', 'videopost',
                     'registration', 'login'):
            r = self.client.get(reverse(name))
            self.assertEqual(r.status_code, 200, name)
        self.assertEqual(self.client.get(reverse('blogpost', args=[self.post.id])).status_code, 200)
        self.assertEqual(self.client.get(reverse('blogpost', args=[9999])).status_code, 404)

    def test_registration_creates_regular_user(self):
        r = self.client.post(reverse('registration'),
                             {'username': 'newbie', 'password1': 'Coffee-2026-xx', 'password2': 'Coffee-2026-xx'})
        self.assertRedirects(r, reverse('home'))
        u = User.objects.get(username='newbie')
        self.assertFalse(u.is_staff or u.is_superuser)
        self.assertTrue(u.is_active)

    def test_login_logout(self):
        self.assertTrue(self.client.login(username='tester', password='Test-pass-2026'))
        r = self.client.get(reverse('home'))
        self.assertContains(r, 'Здравствуйте, ')
        self.assertContains(r, 'tester')
        self.assertContains(r, 'Выйти')
        self.assertNotContains(r, 'Регистрация</a>')
        self.client.post(reverse('logout'))
        self.assertNotContains(self.client.get(reverse('home')), 'Выйти')

    def test_feedback_form(self):
        r = self.client.post(reverse('pool'), {'name': 'А', 'age': 5, 'rating': '5',
                                               'frequency': 'rare', 'message': 'мало'})
        self.assertContains(r, 'text-danger')
        r = self.client.post(reverse('pool'), {'name': 'Иван', 'age': 25, 'rating': '4', 'frequency': 'often',
                                               'sections': ['history'], 'message': 'Отличный сайт, спасибо!'})
        self.assertContains(r, 'Спасибо за отзыв, Иван')

    def test_comments_only_for_authenticated(self):
        url = reverse('blogpost', args=[self.post.id])
        self.client.post(url, {'text': 'аноним'})
        self.assertEqual(Comment.objects.count(), 0)
        self.client.login(username='tester', password='Test-pass-2026')
        r = self.client.post(url, {'text': 'Привет'})
        self.assertRedirects(r, url)
        self.assertEqual(Comment.objects.get().author, self.user)

    def test_newpost_admin_only_with_image(self):
        self.assertRedirects(self.client.get(reverse('newpost')), reverse('home'))
        self.client.login(username='tester', password='Test-pass-2026')
        self.assertRedirects(self.client.get(reverse('newpost')), reverse('home'))
        self.client.login(username='admin', password='Adm1n-pass-2026')
        from PIL import Image
        buf = io.BytesIO()
        Image.new('RGB', (20, 20), (200, 100, 50)).save(buf, 'JPEG')
        r = self.client.post(reverse('newpost'), {
            'title': 'С картинкой', 'description': 'к', 'content': 'т',
            'image': SimpleUploadedFile('pic.jpg', buf.getvalue(), content_type='image/jpeg')})
        self.assertRedirects(r, reverse('blog'))
        post = Blog.objects.get(title='С картинкой')
        self.assertEqual(post.author, self.admin)
        self.assertContains(self.client.get(reverse('blogpost', args=[post.id])), post.image.url)

    def test_admin_panel_has_blog_and_comments(self):
        self.client.login(username='admin', password='Adm1n-pass-2026')
        r = self.client.get('/admin/')
        self.assertContains(r, 'Статьи блога')
        self.assertContains(r, 'Комментарии к статьям блога')

from django.contrib.auth.models import User
from django.db import models

class Course(models.Model):
    title = models.CharField(max_length=200, verbose_name='Название курса')
    description = models.TextField(verbose_name='Описание проекта')
    icon_class = models.CharField(max_length=50, default='bi-cpu', help_text="icon bootstrap")

    def __str__(self):
        return self.title

class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=200)
    video_url = models.URLField(verbose_name='Ссылка на видео', blank=True)
    content = models.TextField(verbose_name='Текст урока')

    def __str__(self):
        return f'{self.course.title} {self.title}'


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='avatars/', default='default.png')
    bio = models.TextField(max_length=500, blank=True)
    # Поле для связи с купленными курсами из маркетплейса
    purchased_courses = models.ManyToManyField('shop.Product', blank=True)

    def __str__(self):
        return f"Профиль {self.user.username}"

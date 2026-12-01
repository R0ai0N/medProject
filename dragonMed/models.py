from django.db import models

# Create your models here.
class Category(models.Model):
    title = models.CharField(max_length=150, unique=True, verbose_name='Название')
    icon = models.ImageField(upload_to='icons/', null=True, blank=True, verbose_name='Иконка')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, verbose_name='Родитель')

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        pass

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'


class Doctor(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Специальность врача')
    full_name = models.CharField(max_length=100, verbose_name='ФИО врача')
    work_experience = models.IntegerField(verbose_name='Стаж врача')
    descr = models.TextField(verbose_name='О враче')
    photo = models.ImageField(upload_to='doctors/', verbose_name='Фото')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата изменения')
    # на самом деле я думала не лучше ли мне тут будет сделать
    # ForeignKey(), т.к у врача мб только одна специальность, а у 1 специальности несколько врачей

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = 'Врач'
        verbose_name_plural = 'Врачи'


class MedService(models.Model):
    title = models.CharField(max_length=150, verbose_name='Название услуги')
    descr = models.TextField(verbose_name='Краткое описание')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, verbose_name='Врач')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата изменения')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Услуга'
        verbose_name_plural = 'Услуги'


class Appointment(models.Model):
    first_name = models.CharField(max_length=100, verbose_name='Имя')
    last_name = models.CharField(max_length=100, verbose_name='Фамилия')
    phone = models.CharField(max_length=20, verbose_name='Номер телефона')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Специальность врача')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

    class Meta:
        verbose_name = 'Запись на прием'
        verbose_name_plural = 'Записи на прием'


class Review(models.Model):
    first_name = models.CharField(max_length=100, verbose_name='Имя')
    last_name = models.CharField(max_length=100, verbose_name='Фамилия')
    text = models.TextField(verbose_name='Текст отзыва')
    rating = models.IntegerField(default=5, verbose_name='Оценка (1-5)')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    def __str__(self):
        # покажет от кого отзыв
        return f'Отзыв от {self.first_name} {self.last_name}'

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        # выведет токо свежие комменты/отзывы сначала
        ordering = ['-created_at']


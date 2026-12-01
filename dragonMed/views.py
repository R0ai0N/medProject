# идея была взята из shox.med.center - shox.hospital
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from django.contrib import messages
from .models import Category, Doctor, MedService, Appointment, Review
from .forms import ReviewForm
# get_object_or_404 - покажет user просто 404 ошибку not found,
# т.к перехватит неправильный или несуществующий запрос,
# вместо того что бы показать error 500 - Internal server error

# я подумала что классы будут чуть легче и удобнее
class MainPageView(ListView):
    model = Doctor
    context_object_name = 'doctors'
    template_name = 'dragonMed/main.html'
    ordering = '-created_at'
    extra_context = {
        'title': 'Главная'
    }


# список врачей и почти вся инфа о них
class DoctorListView(ListView):
    model = Doctor
    context_object_name = 'doctors'
    template_name = 'dragonMed/doctors.html'
    ordering = 'full_name'
    extra_context = {
        'title': 'Наши врачи'
    }


class DoctorDetailView(DetailView):
    model = Doctor
    context_object_name = 'doctor'
    template_name = 'dragonMed/doctor_detail.html'
    extra_context = {
        'title': 'Информация о враче'
    }


# описание об услугах
class ServiceListView(ListView):
    model = MedService
    context_object_name = 'services'
    template_name = 'dragonMed/services.html'
    ordering = 'title'
    # было бы лучше писать сокращенно например медуслуги, но думаю так на сайте будет не оч приятно читать
    extra_context = {
        'title': 'Медицинские услуги'
    }


class ServiceByCategoryView(ListView):
    model = MedService
    context_object_name = 'services'
    template_name = 'dragonMed/services.html'

    def get_queryset(self):
        category = get_object_or_404(Category, pk=self.kwargs['pk'])
        return MedService.objects.filter(doctor_category=category)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        category = get_object_or_404(Category, pk=self.kwargs['pk'])
        context['title'] = category.title
        context['category'] = category

        return context


# о записи - подумала что для мед сайтов лучше записаться, чем авторизоваться, или зарегаться,
# просто оставленная заявка и звонок пациенту думаю гораздо логически эффективнее,
# чем что бы больной с 40 температурой не мог найти контакт скорой помощи из-за долгой регистрации,
# в худшем с аппендицитом :)

# всё что бы записаться
def appointment_view(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        phone = request.POST.get('phone')
        category_id = request.POST.get('category')
        # по id находим  в бдшке
        category = Category.objects.get(pk=category_id)
        Appointment.objects.create(
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            category=category
        )

        return redirect('main')

    categories = Category.objects.all()
    context = {
        'title': 'Запись на прием',
        'categories': categories
    }

    return render(request, 'dragonMed/appointment.html', context)

# результат анализов --> переходит в тг

def results_view(request):
    context = {'title': 'Получить результаты'}

    return render(request, 'dragonMed/results.html', context)

# думаю для hospital лучше не система комментариев, а отзывы с рейтингом
# мини система функций чала - отзывов
def reviews_view(request):
    if request.method == 'POST':
        form = ReviewForm(data=request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            # strip() - отв за пробел и убирает её в ненужном месте,
            # если юзер ввёл имя или фамилию с пробелом он уберёт
            first_name = review.first_name.strip()
            last_name = review.last_name.strip()

            # записан?
            if Appointment.objects.filter(first_name=first_name, last_name=last_name).exists():
                review.first_name = first_name
                review.last_name = last_name
                review.save()
                # сохр в бдшку
                messages.success(request, 'Спасибо! Ваш отзыв успешно опубликован.')
                return redirect('reviews')
            else:
                messages.error(request, 'Ошибка! Оставить отзыв могут только пациенты, записавшиеся на приём!')
                # если не записан и попытался оставить отзыв то лучше что бы на главную перенесло
                # а если сделал ошибку то было бы лучше сделать return redirect('reviews')
                return redirect('main')
    else:
        # пустая форма
        form = ReviewForm()

    reviews = Review.objects.all()
    context = {
        'title': 'Отзывы пациентов',
        'reviews': reviews,
        'form': form
    }

    return render(request, 'dragonMed/reviews.html', context)


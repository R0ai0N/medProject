from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    first_name = forms.CharField(label='Ваше имя', widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Введите имя'
    }))

    last_name = forms.CharField(label='Ваша фамилия', widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Введите фамилию'
    }))

    rating = forms.ChoiceField(
        label='Оценка клинике',
        choices=[
            (5, '⭐⭐⭐⭐⭐ (5/5)'),
            (4, '⭐⭐⭐⭐ (4/5)'),
            (3, '⭐⭐⭐ (3/5)'),
            (2, '⭐⭐ (2/5)'),
            (1, '⭐ (1/5)'),
        ],
        widget=forms.Select(attrs={
            'class': 'form-select'
        })
    )

    text = forms.CharField(label='Ваш отзыв', widget=forms.Textarea(attrs={
        'class': 'form-control',
        'placeholder': 'Расскажите о вашем визите...',
        'style': 'height: 120px;'
    }))

    class Meta:
        model = Review
        fields = ('first_name', 'last_name', 'rating', 'text')


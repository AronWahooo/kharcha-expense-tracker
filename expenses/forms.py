from django import forms
from .models import Expense


class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ['title', 'amount', 'category', 'date', 'note']
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'e.g. Lunch at Thamel',
                'class': 'field-input',
                'autocomplete': 'off',
            }),
            'amount': forms.NumberInput(attrs={
                'placeholder': '0.00',
                'class': 'field-input',
                'min': '0',
                'step': '0.01',
            }),
            'category': forms.Select(attrs={
                'class': 'field-input',
            }),
            'date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'field-input',
            }),
            'note': forms.Textarea(attrs={
                'placeholder': 'Optional note...',
                'class': 'field-input',
                'rows': 2,
            }),
        }

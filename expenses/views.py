from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Sum, Count
from django.utils import timezone
from collections import defaultdict
import json

from .models import Expense
from .forms import ExpenseForm

CATEGORY_COLORS = {
    'Food': '#c8f135',
    'Transport': '#f1d435',
    'Shopping': '#35d4f1',
    'Health': '#f17235',
    'Education': '#b035f1',
    'Other': '#888888',
}


def dashboard(request):
    category_filter = request.GET.get('category', 'All')

    all_expenses = Expense.objects.all()
    if category_filter != 'All':
        expenses = all_expenses.filter(category=category_filter)
    else:
        expenses = all_expenses

    # Stats
    total = all_expenses.aggregate(Sum('amount'))['amount__sum'] or 0
    count = all_expenses.count()

    # Category breakdown for chart
    breakdown = (
        all_expenses
        .values('category')
        .annotate(total=Sum('amount'), count=Count('id'))
        .order_by('-total')
    )
    breakdown_with_colors = [
        {
            'category': b['category'],
            'total': float(b['total']),
            'count': b['count'],
            'color': CATEGORY_COLORS.get(b['category'], '#888'),
            'percent': round(float(b['total']) / float(total) * 100, 1) if total else 0,
        }
        for b in breakdown
    ]

    # Form
    form = ExpenseForm(initial={'date': timezone.now().date()})

    context = {
        'expenses': expenses,
        'form': form,
        'total': total,
        'count': count,
        'category_filter': category_filter,
        'breakdown': breakdown_with_colors,
        'breakdown_json': json.dumps(breakdown_with_colors),
        'categories': ['All', 'Food', 'Transport', 'Shopping', 'Health', 'Education', 'Other'],
    }
    return render(request, 'expenses/dashboard.html', context)


def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, f'Expense "{form.cleaned_data["title"]}" added successfully!')
        else:
            messages.error(request, 'Please fill in all required fields correctly.')
    return redirect('dashboard')


def delete_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    if request.method == 'POST':
        name = expense.title
        expense.delete()
        messages.success(request, f'"{name}" deleted.')
    return redirect('dashboard')


def summary(request):
    all_expenses = Expense.objects.all()
    total = all_expenses.aggregate(Sum('amount'))['amount__sum'] or 0
    breakdown = (
        all_expenses
        .values('category')
        .annotate(total=Sum('amount'), count=Count('id'))
        .order_by('-total')
    )
    breakdown_with_colors = [
        {
            'category': b['category'],
            'total': float(b['total']),
            'count': b['count'],
            'color': CATEGORY_COLORS.get(b['category'], '#888'),
            'percent': round(float(b['total']) / float(total) * 100, 1) if total else 0,
        }
        for b in breakdown
    ]
    context = {
        'breakdown': breakdown_with_colors,
        'total': total,
        'count': all_expenses.count(),
    }
    return render(request, 'expenses/summary.html', context)

from django.shortcuts import render
from .models import *


from django.db.models import Sum, F


def app(request):
    result = (
        Publication_house
        .objects
        .annotate(
            book_count = models.Count('book')
        ).order_by('name')
    )

    return render(request, 'books.html', {'books':result})

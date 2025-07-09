
from django.shortcuts import render
from django.http import HttpResponse
from .models import CourrierEntrant, CourrierSortant

def index(request):
    return render(request, 'courrier/index.html')

def courrier_entrant_list(request):
    courriers = CourrierEntrant.objects.all()
    return render(request, 'courrier/courrier_entrant_list.html', {'courriers': courriers})

def courrier_sortant_list(request):
    courriers = CourrierSortant.objects.all()
    return render(request, 'courrier/courrier_sortant_list.html', {'courriers': courriers})

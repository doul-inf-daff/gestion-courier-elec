
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import CourrierEntrant, CourrierSortant, PieceJointe
from .forms import CourrierEntrantForm, CourrierSortantForm
import os

def handle_multiple_files(files_list, courrier_instance):
    """Handle multiple file uploads for a courrier instance"""
    if files_list:
        for uploaded_file in files_list:
            piece_jointe = PieceJointe.objects.create(
                fichier=uploaded_file,
                nom_original=uploaded_file.name,
                taille=uploaded_file.size
            )
            courrier_instance.pieces_jointes.add(piece_jointe)

def index(request):
    return render(request, 'courrier/index.html')

def courrier_entrant_list(request):
    courriers = CourrierEntrant.objects.all().order_by('-date_creation')
    return render(request, 'courrier/courrier_entrant_list.html', {'courriers': courriers})

def courrier_sortant_list(request):
    courriers = CourrierSortant.objects.all().order_by('-date_creation')
    return render(request, 'courrier/courrier_sortant_list.html', {'courriers': courriers})

def courrier_entrant_detail(request, pk):
    courrier = get_object_or_404(CourrierEntrant, pk=pk)
    return render(request, 'courrier/courrier_entrant_detail.html', {'courrier': courrier})

def courrier_sortant_detail(request, pk):
    courrier = get_object_or_404(CourrierSortant, pk=pk)
    return render(request, 'courrier/courrier_sortant_detail.html', {'courrier': courrier})

@login_required
def courrier_entrant_create(request):
    if request.method == 'POST':
        form = CourrierEntrantForm(request.POST, request.FILES)
        if form.is_valid():
            courrier = form.save(commit=False)
            courrier.cree_par = request.user
            courrier.save()
            
            # Handle multiple file uploads
            files = request.FILES.getlist('files')
            handle_multiple_files(files, courrier)
            
            messages.success(request, 'Courrier entrant créé avec succès!')
            return redirect('courrier:courrier_entrant_detail', pk=courrier.pk)
    else:
        form = CourrierEntrantForm()
    return render(request, 'courrier/courrier_entrant_form.html', {'form': form, 'action': 'Créer'})

@login_required
def courrier_entrant_update(request, pk):
    courrier = get_object_or_404(CourrierEntrant, pk=pk)
    if request.method == 'POST':
        form = CourrierEntrantForm(request.POST, request.FILES, instance=courrier)
        if form.is_valid():
            form.save()
            
            # Handle new file uploads
            files = request.FILES.getlist('files')
            handle_multiple_files(files, courrier)
            
            messages.success(request, 'Courrier entrant mis à jour avec succès!')
            return redirect('courrier:courrier_entrant_detail', pk=courrier.pk)
    else:
        form = CourrierEntrantForm(instance=courrier)
    return render(request, 'courrier/courrier_entrant_form.html', {
        'form': form, 
        'courrier': courrier, 
        'action': 'Modifier'
    })

@login_required
def courrier_sortant_create(request):
    if request.method == 'POST':
        form = CourrierSortantForm(request.POST, request.FILES)
        if form.is_valid():
            courrier = form.save(commit=False)
            courrier.cree_par = request.user
            courrier.save()
            
            # Handle multiple file uploads
            files = request.FILES.getlist('files')
            handle_multiple_files(files, courrier)
            
            messages.success(request, 'Courrier sortant créé avec succès!')
            return redirect('courrier:courrier_sortant_detail', pk=courrier.pk)
    else:
        form = CourrierSortantForm()
    return render(request, 'courrier/courrier_sortant_form.html', {'form': form, 'action': 'Créer'})

@login_required
def courrier_sortant_update(request, pk):
    courrier = get_object_or_404(CourrierSortant, pk=pk)
    if request.method == 'POST':
        form = CourrierSortantForm(request.POST, request.FILES, instance=courrier)
        if form.is_valid():
            form.save()
            
            # Handle new file uploads
            files = request.FILES.getlist('files')
            handle_multiple_files(files, courrier)
            
            messages.success(request, 'Courrier sortant mis à jour avec succès!')
            return redirect('courrier:courrier_sortant_detail', pk=courrier.pk)
    else:
        form = CourrierSortantForm(instance=courrier)
    return render(request, 'courrier/courrier_sortant_form.html', {
        'form': form, 
        'courrier': courrier, 
        'action': 'Modifier'
    })

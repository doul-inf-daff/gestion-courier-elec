from django import forms
from .models import CourrierEntrant, CourrierSortant, TypeCourrier

class CourrierEntrantForm(forms.ModelForm):
    class Meta:
        model = CourrierEntrant
        fields = [
            'numero_enregistrement', 'date_reception', 'expediteur', 
            'contact_expediteur', 'destinataire_interne', 'objet',
            'type_courrier', 'statut', 'priorite', 'reference_anterieure',
            'pieces_jointes'
        ]
        widgets = {
            'date_reception': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'numero_enregistrement': forms.TextInput(attrs={'class': 'form-control'}),
            'expediteur': forms.TextInput(attrs={'class': 'form-control'}),
            'contact_expediteur': forms.EmailInput(attrs={'class': 'form-control'}),
            'destinataire_interne': forms.TextInput(attrs={'class': 'form-control'}),
            'objet': forms.TextInput(attrs={'class': 'form-control'}),
            'type_courrier': forms.Select(attrs={'class': 'form-control'}),
            'statut': forms.Select(attrs={'class': 'form-control'}, choices=[
                ('En attente', 'En attente'),
                ('En cours', 'En cours'),
                ('Traité', 'Traité'),
                ('Archivé', 'Archivé'),
            ]),
            'priorite': forms.Select(attrs={'class': 'form-control'}, choices=[
                ('Faible', 'Faible'),
                ('Normale', 'Normale'),
                ('Élevée', 'Élevée'),
                ('Urgente', 'Urgente'),
            ]),
            'reference_anterieure': forms.TextInput(attrs={'class': 'form-control'}),
            'pieces_jointes': forms.ClearableFileInput(attrs={
                'class': 'form-control', 
                'accept': '.pdf,.doc,.docx,.jpg,.jpeg,.png',
                'multiple': True
            }),
        }

class CourrierSortantForm(forms.ModelForm):
    class Meta:
        model = CourrierSortant
        fields = [
            'numero_enregistrement', 'date_envoi', 'destinataire',
            'contact_destinataire', 'objet', 'type_courrier', 'statut',
            'reference_anterieure', 'pieces_jointes'
        ]
        widgets = {
            'date_envoi': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'numero_enregistrement': forms.TextInput(attrs={'class': 'form-control'}),
            'destinataire': forms.TextInput(attrs={'class': 'form-control'}),
            'contact_destinataire': forms.EmailInput(attrs={'class': 'form-control'}),
            'objet': forms.TextInput(attrs={'class': 'form-control'}),
            'type_courrier': forms.Select(attrs={'class': 'form-control'}),
            'statut': forms.Select(attrs={'class': 'form-control'}, choices=[
                ('En attente', 'En attente'),
                ('En cours', 'En cours'),
                ('Envoyé', 'Envoyé'),
                ('Livré', 'Livré'),
                ('Archivé', 'Archivé'),
            ]),
            'reference_anterieure': forms.TextInput(attrs={'class': 'form-control'}),
            'pieces_jointes': forms.ClearableFileInput(attrs={
                'class': 'form-control', 
                'accept': '.pdf,.doc,.docx,.jpg,.jpeg,.png',
                'multiple': True
            }),
        }

from django import forms
from .models import CourrierEntrant, CourrierSortant, TypeCourrier

class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True

class MultipleFileField(forms.FileField):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("widget", MultipleFileInput())
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):
        single_file_clean = super().clean
        if isinstance(data, (list, tuple)):
            result = [single_file_clean(d, initial) for d in data]
        else:
            result = single_file_clean(data, initial)
        return result

class CourrierEntrantForm(forms.ModelForm):
    files = MultipleFileField(
        required=False,
        help_text='Sélectionnez un ou plusieurs fichiers'
    )

    class Meta:
        model = CourrierEntrant
        fields = [
            'numero_enregistrement', 'date_reception', 'expediteur', 
            'contact_expediteur', 'destinataire_interne', 'objet',
            'type_courrier', 'statut', 'priorite', 'reference_anterieure',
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
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['files'].widget.attrs.update({
            'class': 'form-control-file',
            'multiple': True
        })

class CourrierSortantForm(forms.ModelForm):
    files = MultipleFileField(
        required=False,
        help_text='Sélectionnez un ou plusieurs fichiers'
    )

    class Meta:
        model = CourrierSortant
        fields = [
            'numero_enregistrement', 'date_envoi', 'destinataire',
            'contact_destinataire', 'objet', 'type_courrier', 'statut',
            'reference_anterieure',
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
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['files'].widget.attrs.update({
            'class': 'form-control-file',
            'multiple': True
        })

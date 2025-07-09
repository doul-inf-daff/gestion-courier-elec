# Updated models to support multiple file attachments for courrier system
from django.db import models
from django.contrib.auth.models import AbstractUser

class Role(models.Model):
    nom = models.CharField(max_length=50)
    description = models.TextField()

    def __str__(self):
        return self.nom

class Utilisateur(AbstractUser):
    nom = models.CharField(max_length=150)
    email = models.CharField(max_length=150)
    password = models.CharField(max_length=128)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)

    def __str__(self):
        return self.username

class TypeCourrier(models.Model):
    nom = models.CharField(max_length=50)
    description = models.TextField()

    def __str__(self):
        return self.nom

class PieceJointe(models.Model):
    fichier = models.FileField(upload_to='courrier/pieces_jointes/')
    nom = models.CharField(max_length=255, blank=True)  # Optional: Store original filename
    nom_original = models.CharField(max_length=255, blank=True)
    taille = models.BigIntegerField(null=True, blank=True)
    date_upload = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nom_original or self.nom or self.fichier.name

class CourrierEntrant(models.Model):
    numero_enregistrement = models.CharField(max_length=50)
    date_reception = models.DateField()
    expediteur = models.CharField(max_length=255)
    contact_expediteur = models.CharField(max_length=255)
    destinataire_interne = models.CharField(max_length=255)
    objet = models.CharField(max_length=255)
    type_courrier = models.ForeignKey(TypeCourrier, on_delete=models.CASCADE)
    statut = models.CharField(max_length=20)
    priorite = models.CharField(max_length=10)
    reference_anterieure = models.CharField(max_length=255)
    pieces_jointes = models.ManyToManyField(PieceJointe, blank=True)
    cree_par = models.ForeignKey(Utilisateur, on_delete=models.CASCADE)
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.numero_enregistrement} - {self.objet}"

class CourrierSortant(models.Model):
    numero_enregistrement = models.CharField(max_length=50)
    date_envoi = models.DateField()
    destinataire = models.CharField(max_length=255)
    contact_destinataire = models.CharField(max_length=255)
    objet = models.CharField(max_length=255)
    type_courrier = models.ForeignKey(TypeCourrier, on_delete=models.CASCADE)
    statut = models.CharField(max_length=20)
    reference_anterieure = models.CharField(max_length=255)
    pieces_jointes = models.ManyToManyField(PieceJointe, blank=True)
    cree_par = models.ForeignKey(Utilisateur, on_delete=models.CASCADE)
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.numero_enregistrement} - {self.objet}"
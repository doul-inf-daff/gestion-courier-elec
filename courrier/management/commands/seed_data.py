
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from courrier.models import Role, TypeCourrier, CourrierEntrant, CourrierSortant
from django.utils import timezone
from datetime import date, timedelta
import random

User = get_user_model()

class Command(BaseCommand):
    help = 'Seed database with fake data'

    def handle(self, *args, **options):
        # Create roles
        admin_role, _ = Role.objects.get_or_create(
            nom='Administrateur',
            defaults={'description': 'Administrateur système avec tous les privilèges'}
        )
        
        user_role, _ = Role.objects.get_or_create(
            nom='Utilisateur',
            defaults={'description': 'Utilisateur standard'}
        )
        
        secretary_role, _ = Role.objects.get_or_create(
            nom='Secrétaire',
            defaults={'description': 'Secrétaire de direction'}
        )

        # Create courrier types
        type_courrier_data = [
            ('Courrier officiel', 'Courrier officiel de l\'administration'),
            ('Demande', 'Demande de documents ou services'),
            ('Réponse', 'Réponse à une demande'),
            ('Information', 'Courrier d\'information'),
            ('Invitation', 'Invitation à un événement'),
            ('Facture', 'Facture de service'),
            ('Réclamation', 'Réclamation client'),
        ]
        
        types = []
        for nom, description in type_courrier_data:
            type_obj, _ = TypeCourrier.objects.get_or_create(
                nom=nom,
                defaults={'description': description}
            )
            types.append(type_obj)

        # Delete existing admin user if exists
        try:
            existing_user = User.objects.get(username='admin')
            existing_user.delete()
            self.stdout.write(self.style.SUCCESS('Deleted existing admin user'))
        except User.DoesNotExist:
            pass

        # Create admin user
        admin_user = User.objects.create_superuser(
            username='admin',
            email='douldaff@gmail.com',
            password='admin1234',
            nom='Administrateur Principal',
            role=admin_role
        )

        # Create additional users
        users_data = [
            ('marie.dupont', 'Marie Dupont', 'marie.dupont@example.com', secretary_role),
            ('jean.martin', 'Jean Martin', 'jean.martin@example.com', user_role),
            ('sophie.bernard', 'Sophie Bernard', 'sophie.bernard@example.com', user_role),
            ('pierre.durand', 'Pierre Durand', 'pierre.durand@example.com', secretary_role),
        ]

        users = [admin_user]
        for username, nom, email, role in users_data:
            user = User.objects.create_user(
                username=username,
                email=email,
                password='password123',
                nom=nom,
                role=role
            )
            users.append(user)

        # Create sample courrier entrant
        expediteurs = [
            'Ministère de l\'Éducation',
            'Préfecture de la région',
            'Mairie de Paris',
            'Direction générale des impôts',
            'Caisse d\'allocations familiales',
            'Conseil régional',
            'Université de Lyon',
            'Chambre de commerce',
            'Association des maires',
            'Service public de l\'emploi'
        ]

        objets_entrant = [
            'Demande de subvention pour projet éducatif',
            'Invitation à la réunion du conseil',
            'Notification de changement de réglementation',
            'Demande d\'information budgétaire',
            'Convocation à l\'assemblée générale',
            'Rapport d\'activité annuel',
            'Proposition de partenariat',
            'Demande de documentation technique',
            'Invitation à la conférence',
            'Notification de mise à jour'
        ]

        statuts = ['En attente', 'En cours', 'Traité', 'Archivé']
        priorites = ['Faible', 'Normale', 'Élevée', 'Urgente']

        for i in range(25):
            CourrierEntrant.objects.create(
                numero_enregistrement=f'ENT-2025-{str(i+1).zfill(4)}',
                date_reception=date.today() - timedelta(days=random.randint(0, 90)),
                expediteur=random.choice(expediteurs),
                contact_expediteur=f'contact{i+1}@example.com',
                destinataire_interne=random.choice(users).nom,
                objet=random.choice(objets_entrant),
                type_courrier=random.choice(types),
                statut=random.choice(statuts),
                priorite=random.choice(priorites),
                reference_anterieure=f'REF-{random.randint(1000, 9999)}' if random.choice([True, False]) else '',
                pieces_jointes='Document.pdf' if random.choice([True, False]) else '',
                cree_par=random.choice(users)
            )

        # Create sample courrier sortant
        destinataires = [
            'Direction départementale',
            'Service comptabilité',
            'Fournisseur ABC',
            'Client XYZ',
            'Partenaire commercial',
            'Organisme de formation',
            'Société de conseil',
            'Établissement bancaire',
            'Compagnie d\'assurance',
            'Prestataire de service'
        ]

        objets_sortant = [
            'Réponse à votre demande de renseignements',
            'Transmission du rapport mensuel',
            'Confirmation de commande',
            'Invitation à notre événement',
            'Demande de devis',
            'Notification de livraison',
            'Facture mensuelle',
            'Accord de partenariat',
            'Demande d\'informations complémentaires',
            'Remerciements pour votre collaboration'
        ]

        for i in range(20):
            CourrierSortant.objects.create(
                numero_enregistrement=f'SOR-2025-{str(i+1).zfill(4)}',
                date_envoi=date.today() - timedelta(days=random.randint(0, 60)),
                destinataire=random.choice(destinataires),
                contact_destinataire=f'dest{i+1}@example.com',
                objet=random.choice(objets_sortant),
                type_courrier=random.choice(types),
                statut=random.choice(statuts),
                reference_anterieure=f'REF-{random.randint(1000, 9999)}' if random.choice([True, False]) else '',
                pieces_jointes='Document.pdf' if random.choice([True, False]) else '',
                cree_par=random.choice(users)
            )

        self.stdout.write(self.style.SUCCESS('Successfully seeded database with:'))
        self.stdout.write(f'- {Role.objects.count()} roles')
        self.stdout.write(f'- {TypeCourrier.objects.count()} types de courrier')
        self.stdout.write(f'- {User.objects.count()} utilisateurs')
        self.stdout.write(f'- {CourrierEntrant.objects.count()} courriers entrants')
        self.stdout.write(f'- {CourrierSortant.objects.count()} courriers sortants')
        self.stdout.write(self.style.SUCCESS('Admin user: admin / admin1234'))

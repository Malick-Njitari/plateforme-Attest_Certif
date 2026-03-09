from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
import uuid

class Utilisateur(AbstractUser):
    """Modèle d'utilisateur personnalisé avec rôles"""
    ROLE_CHOICES = [
        ('admin', 'Administrateur'),
        ('gestionnaire', 'Gestionnaire de Certificats'),
        ('utilisateur', 'Utilisateur Simple'),
    ]
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='utilisateur')
    telephone = models.CharField(max_length=20, blank=True, null=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    est_actif = models.BooleanField(default=True)
    cree_par = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True)
    
    class Meta:
        verbose_name = "Utilisateur"
        verbose_name_plural = "Utilisateurs"
    
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
    
    def peut_creer_utilisateurs(self):
        return self.role == 'admin'
    
    def peut_generer_certificats(self):
        return self.role in ['admin', 'gestionnaire']
    
    def peut_voir_tous_certificats(self):
        return self.role in ['admin', 'gestionnaire']

class Citoyen(models.Model):
    SEXE_CHOICES = [
        ('M', 'Masculin'),
        ('F', 'Féminin'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_naissance = models.DateField()
    lieu_naissance = models.CharField(max_length=100)
    sexe = models.CharField(max_length=1, choices=SEXE_CHOICES)
    numero_cni = models.CharField(max_length=50, unique=True)
    telephone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    adresse = models.TextField(blank=True, null=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Citoyen"
        verbose_name_plural = "Citoyens"
    
    def __str__(self):
        return f"{self.prenom} {self.nom}"
    
    def get_full_name(self):
        return f"{self.prenom} {self.nom}"

class Formation(models.Model):
    TYPE_CERTIFICATION_CHOICES = [
        ('CQP', 'Certificat de Qualification Professionnelle'),
        ('DQP', 'Diplôme de Qualification Professionnelle'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    titre = models.CharField(max_length=200)
    description = models.TextField()
    duree_heures = models.IntegerField()
    domaine = models.CharField(max_length=100)
    type_certification = models.CharField(max_length=3, choices=TYPE_CERTIFICATION_CHOICES, default='CQP')
    decision = models.CharField(max_length=50, default='Décision', help_text="Décision de la formation")
    date_creation = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Formation"
        verbose_name_plural = "Formations"
    
    def __str__(self):
        return f"{self.titre} ({self.get_type_certification_display()})"

class Certificat(models.Model):
    DECISION_CHOICES = [
        ('Admis', 'Admis'),
        ('Echec', 'Échec'),
    ]
    
    MENTION_CHOICES = [
        ('Satisfaisant', 'Admis(e) avec la mention : Satisfaisant'),
        ('Bien', 'Admis(e) avec la mention : Bien'),
        ('Très Bien', 'Admis(e) avec la mention : Très Bien'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    numero_certificat = models.CharField(max_length=50, unique=True, default='')
    citoyen = models.ForeignKey(Citoyen, on_delete=models.CASCADE)
    formation = models.ForeignKey(Formation, on_delete=models.CASCADE)
    date_debut = models.DateField()
    date_fin = models.DateField()
    date_obtention = models.DateField(default=timezone.now)
    decision = models.CharField(max_length=10, choices=DECISION_CHOICES)
    mention = models.CharField(max_length=20, choices=MENTION_CHOICES, blank=True, null=True)
    session = models.CharField(max_length=100, blank=True, null=True, help_text="Ex: Septembre 2025")
    niveau = models.CharField(max_length=50, blank=True, null=True, help_text="Ex: 5ème-6ème")
    specialite = models.CharField(max_length=200, blank=True, null=True, help_text="Spécialité du candidat")
    genere_le = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    
    class Meta:
        verbose_name = "Certificat"
        verbose_name_plural = "Certificats"
    
    def __str__(self):
        return f"Certificat {self.numero_certificat} - {self.citoyen.get_full_name()}"
    
    def save(self, *args, **kwargs):
        if not self.numero_certificat or self.numero_certificat == '':
            import uuid as uuid_lib
            unique_id = str(uuid_lib.uuid4())[:8].upper()
            date_str = timezone.now().strftime('%Y%m%d')
            self.numero_certificat = f"CERT-{date_str}-{unique_id}"
        super().save(*args, **kwargs)
    
    def clean(self):
        if self.decision == 'Admis' and not self.mention:
            from django.core.exceptions import ValidationError
            raise ValidationError("La mention est obligatoire si la décision est 'Admis'.")
        
        if self.decision == 'Echec' and self.mention:
            from django.core.exceptions import ValidationError
            raise ValidationError("La mention ne peut pas être spécifiée si la décision est 'Échec'.")

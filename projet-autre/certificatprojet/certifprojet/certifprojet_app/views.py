from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.http import HttpResponse, JsonResponse
from django.core.exceptions import ValidationError
from django.template.loader import render_to_string
from django.db.models import Q
from django.views.decorators.http import require_http_methods
from django.utils.translation import activate
from functools import wraps
import uuid
import random
import string
from .models import Utilisateur, Citoyen, Formation, Certificat
import os
from datetime import datetime
from django.conf import settings
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.colors import black, blue, darkblue, Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from io import BytesIO

# Décorateurs pour contrôle d'accès par rôle
def admin_required(view_func):
    """Décorateur pour restreindre l'accès aux administrateurs"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Vous devez être connecté.')
            return redirect('page_connexion')
        if request.user.role != 'admin':
            messages.error(request, 'Accès refusé. Seuls les administrateurs peuvent accéder à cette page.')
            return redirect('tableau_de_bord')
        return view_func(request, *args, **kwargs)
    return wrapper

def gestionnaire_required(view_func):
    """Décorateur pour restreindre l'accès aux gestionnaires et administrateurs"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Vous devez être connecté.')
            return redirect('page_connexion')
        if request.user.role not in ['admin', 'gestionnaire']:
            messages.error(request, 'Accès refusé. Vous n\'avez pas les droits nécessaires.')
            return redirect('tableau_de_bord')
        return view_func(request, *args, **kwargs)
    return wrapper

def page_accueil(request):
    """Page d'accueil - redirection selon l'authentification"""
    if request.user.is_authenticated:
        return redirect('tableau_de_bord')
    return render(request, 'certifprojet_app/accueil.html')

def page_connexion(request):
    """Page de connexion pour l'administrateur et les utilisateurs"""
    if request.user.is_authenticated:
        return redirect('tableau_de_bord')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            if user.est_actif:
                login(request, user)
                messages.success(request, f'Bienvenue {user.get_full_name() or user.username}!')
                return redirect('tableau_de_bord')
            else:
                messages.error(request, 'Votre compte a été désactivé.')
        else:
            messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect.')
    
    return render(request, 'certifprojet_app/connexion.html')

def deconnexion(request):
    """Déconnexion de l'utilisateur"""
    logout(request)
    messages.info(request, 'Vous avez été déconnecté avec succès.')
    return redirect('page_connexion')

@login_required
def tableau_de_bord(request):
    """Tableau de bord principal avec accès selon les rôles"""
    context = {
        'total_certificats': Certificat.objects.count(),
        'total_citoyens': Citoyen.objects.count(),
        'total_formations': Formation.objects.count(),
        'total_utilisateurs': Utilisateur.objects.count(),
        'certificats_recents': Certificat.objects.all().order_by('-genere_le')[:5],
    }
    
    # Statistiques selon le rôle
    if request.user.peut_voir_tous_certificats():
        context['certificats_par_mois'] = Certificat.objects.all()
    else:
        # Pour l'instant, on ne filtre pas par créateur car la colonne n'existe pas encore
        context['certificats_utilisateur'] = Certificat.objects.all()
    
    return render(request, 'certifprojet_app/tableau_de_bord.html', context)

@login_required
def liste_utilisateurs(request):
    """Liste des utilisateurs (admin uniquement)"""
    if not request.user.peut_creer_utilisateurs():
        messages.error(request, 'Accès refusé. Vous n\'avez pas les droits nécessaires.')
        return redirect('tableau_de_bord')
    
    utilisateurs = Utilisateur.objects.all().order_by('-date_creation')
    paginator = Paginator(utilisateurs, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'certifprojet_app/liste_utilisateurs.html', {
        'page_obj': page_obj,
        'utilisateurs': utilisateurs
    })

@login_required
def creer_utilisateur(request):
    """Créer un nouvel utilisateur (admin uniquement)"""
    if not request.user.peut_creer_utilisateurs():
        messages.error(request, 'Accès refusé. Vous n\'avez pas les droits nécessaires.')
        return redirect('tableau_de_bord')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        password = request.POST.get('password')
        role = request.POST.get('role')
        telephone = request.POST.get('telephone')
        
        # Vérification si l'utilisateur existe déjà
        if Utilisateur.objects.filter(username=username).exists():
            messages.error(request, 'Ce nom d\'utilisateur existe déjà.')
            return render(request, 'certifprojet_app/creer_utilisateur.html')
        
        # Création de l'utilisateur
        utilisateur = Utilisateur.objects.create_user(
            username=username,
            email=email,
            first_name=first_name,
            last_name=last_name,
            password=password,
            role=role,
            telephone=telephone,
            est_actif=True,  # Activer l'utilisateur par défaut
        )
        
        messages.success(request, f'L\'utilisateur {username} a été créé avec succès.')
        return redirect('liste_utilisateurs')
    
    return render(request, 'certifprojet_app/creer_utilisateur.html')

@login_required
def modifier_utilisateur(request, utilisateur_id):
    """Modifier un utilisateur (admin uniquement)"""
    if not request.user.peut_creer_utilisateurs():
        messages.error(request, 'Accès refusé. Vous n\'avez pas les droits nécessaires.')
        return redirect('tableau_de_bord')
    
    utilisateur = get_object_or_404(Utilisateur, id=utilisateur_id)
    
    # Empêcher la modification de son propre compte par l'utilisateur lui-même
    if utilisateur.id == request.user.id:
        messages.error(request, 'Vous ne pouvez pas modifier votre propre compte. Seul le super administrateur peut le faire.')
        return redirect('liste_utilisateurs')
    
    if request.method == 'POST':
        utilisateur.email = request.POST.get('email', utilisateur.email)
        utilisateur.first_name = request.POST.get('first_name', utilisateur.first_name)
        utilisateur.last_name = request.POST.get('last_name', utilisateur.last_name)
        utilisateur.role = request.POST.get('role', utilisateur.role)
        utilisateur.telephone = request.POST.get('telephone', utilisateur.telephone)
        utilisateur.est_actif = 'est_actif' in request.POST
        
        # Changement de mot de passe si fourni
        password = request.POST.get('password')
        if password:
            utilisateur.set_password(password)
        
        utilisateur.save()
        messages.success(request, f'L\'utilisateur {utilisateur.username} a été modifié avec succès.')
        return redirect('liste_utilisateurs')
    
    return render(request, 'certifprojet_app/modifier_utilisateur.html', {
        'utilisateur': utilisateur
    })

@login_required
def supprimer_utilisateur(request, utilisateur_id):
    """Supprimer un utilisateur (admin uniquement)"""
    if not request.user.peut_creer_utilisateurs():
        messages.error(request, 'Accès refusé. Vous n\'avez pas les droits nécessaires.')
        return redirect('tableau_de_bord')
    
    utilisateur = get_object_or_404(Utilisateur, id=utilisateur_id)
    
    # Empêcher la suppression de soi-même
    if utilisateur == request.user:
        messages.error(request, 'Vous ne pouvez pas supprimer votre propre compte.')
        return redirect('liste_utilisateurs')
    
    username = utilisateur.username
    utilisateur.delete()
    messages.success(request, f'L\'utilisateur {username} a été supprimé avec succès.')
    return redirect('liste_utilisateurs')

def liste_citoyens(request):
    """Liste de tous les citoyens"""
    citoyens = Citoyen.objects.all().order_by('nom', 'prenom')
    return render(request, 'certifprojet_app/liste_citoyens.html', {'citoyens': citoyens})

def liste_certificats(request):
    """Liste de tous les certificats"""
    certificats = Certificat.objects.select_related('citoyen', 'formation').order_by('-genere_le')
    return render(request, 'certifprojet_app/liste_certificats.html', {'certificats': certificats})

@gestionnaire_required
def liste_formations(request):
    """Liste de toutes les formations"""
    formations = Formation.objects.all().order_by('titre')
    return render(request, 'certifprojet_app/liste_formations.html', {'formations': formations})

def generer_certificat(request, certificat_id):
    """Génère et affiche le certificat avec options de téléchargement et d'impression"""
    certificat = get_object_or_404(Certificat, id=certificat_id)
    
    context = {
        'certificat': certificat,
        'citoyen': certificat.citoyen,
        'formation': certificat.formation,
        'numero_certificat': certificat.numero_certificat,
        'decision': certificat.decision,
        'date_debut': certificat.date_debut,
        'date_fin': certificat.date_fin,
        'date_obtention': certificat.date_obtention,
        'mention': certificat.get_mention_display() if certificat.mention else '',
        'session': certificat.session,
        'niveau': certificat.niveau,
        'specialite': certificat.specialite,
    }
    
    return render(request, 'certifprojet_app/certificat_template.html', context)

def visualiser_certificat(request, certificat_id):
    """Affiche une page de visualisation avec options de téléchargement et d'impression"""
    certificat = get_object_or_404(Certificat, id=certificat_id)
    return render(request, 'certifprojet_app/visualiser_certificat.html', {'certificat': certificat})

def verifier_certificat(request):
    """Page de vérification des certificats via QR code"""
    cert_param = request.GET.get('cert', '').strip()
    certificat = None
    valide = False
    numero = ''
    
    if cert_param:
        try:
            certificat = Certificat.objects.get(numero_certificat=cert_param)
            valide = True
        except Certificat.DoesNotExist:
            numero = cert_param
            valide = False
        
        return render(request, 'certifprojet_app/verification_result.html', {
            'certificat': certificat,
            'valide': valide,
            'numero': numero,
            'from_qr': True
        })
    
    if request.method == 'POST':
        numero_certificat = request.POST.get('numero_certificat', '').strip()
        
        if numero_certificat:
            try:
                certificat = Certificat.objects.get(numero_certificat=numero_certificat)
                valide = True
            except Certificat.DoesNotExist:
                numero = numero_certificat
                valide = False
            
            return render(request, 'certifprojet_app/verification_result.html', {
                'certificat': certificat,
                'valide': valide,
                'numero': numero
            })
    
    return render(request, 'certifprojet_app/verifier_certificat.html')

def telecharger_certificat(request, certificat_id):
    """Télécharge le PDF d'un certificat"""
    certificat = get_object_or_404(Certificat, id=certificat_id)
    
    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    
    vert = (0.094, 0.545, 0.196)
    rouge = (0.906, 0.149, 0.255)
    jaune = (1.0, 0.843, 0.0)
    
    p.setStrokeColor(black)
    p.setLineWidth(3)
    p.rect(1*cm, 1*cm, width - 2*cm, height - 2*cm)
    
    p.setStrokeColor(jaune)
    p.setLineWidth(1)
    p.rect(1.2*cm, 1.2*cm, width - 2.4*cm, height - 2.4*cm)
    
    p.setFillColor(vert)
    p.setFont("Helvetica-Bold", 14)
    p.drawCentredString(width/2, height - 3.5*cm, "RÉPUBLIQUE DU CAMEROUN")
    
    p.setFillColor(black)
    p.setFont("Helvetica-Bold", 12)
    p.drawCentredString(width/2, height - 4*cm, "MINISTÈRE DE L'EMPLOI ET DE LA FORMATION PROFESSIONNELLE")
    
    p.setStrokeColor(vert)
    p.setLineWidth(2)
    p.line(3*cm, height - 4.5*cm, width - 3*cm, height - 4.5*cm)
    
    p.setStrokeColor(jaune)
    p.setLineWidth(1)
    p.line(3*cm, height - 4.6*cm, width - 3*cm, height - 4.6*cm)
    
    p.setFillColor(rouge)
    p.setFont("Helvetica-Bold", 20)
    type_certif = certificat.formation.get_type_certification_display()
    p.drawCentredString(width/2, height - 7*cm, type_certif.upper())
    
    p.setFillColor(black)
    p.setFont("Helvetica", 13)
    texte_intro = "Le Ministère de l'Emploi et de la Formation Professionnelle, par la présente certifie que :"
    p.drawCentredString(width/2, height - 9.5*cm, texte_intro)
    
    info_y = height - 11*cm
    p.setFont("Helvetica-Bold", 14)
    p.setFillColor(vert)
    citoyen_info = f"{certificat.citoyen.prenom.upper()} {certificat.citoyen.nom.upper()}"
    p.drawCentredString(width/2, info_y, citoyen_info)
    
    p.setFont("Helvetica", 11)
    p.setFillColor(black)
    p.drawCentredString(width/2, info_y - 0.7*cm, f"Né(e) le {certificat.citoyen.date_naissance.strftime('%d/%m/%Y')} à {certificat.citoyen.lieu_naissance}")
    p.drawCentredString(width/2, info_y - 1.4*cm, f"Titulaire de la Carte Nationale d'Identité N° : {certificat.citoyen.numero_cni}")
    
    p.setStrokeColor(jaune)
    p.setLineWidth(1)
    p.line(4*cm, info_y - 2*cm, width - 4*cm, info_y - 2*cm)
    
    p.setFont("Helvetica-Bold", 12)
    if certificat.decision == 'Admis':
        section_text = "A SUIVI AVEC SUCCÈS LA FORMATION SUIVANTE :"
        p.setFillColor(rouge)
    else:
        section_text = "N'A PAS RÉUSSI LA FORMATION SUIVANTE :"
        p.setFillColor(Color(0.8, 0.2, 0.2))
    
    p.drawCentredString(width/2, info_y - 2.8*cm, section_text)
    
    p.setFont("Helvetica-Bold", 13)
    p.setFillColor(black)
    p.drawCentredString(width/2, info_y - 3.8*cm, certificat.formation.titre.upper())
    
    p.setFont("Helvetica", 11)
    formation_details = [
        f"Décision : {certificat.decision}",
        f"Durée : {certificat.formation.duree_heures} heures",
        f"Domaine : {certificat.formation.domaine}",
        f"Type : {certificat.formation.get_type_certification_display()}"
    ]
    
    for i, detail in enumerate(formation_details):
        p.drawCentredString(width/2, info_y - 4.5*cm - i*0.6*cm, detail)
    
    p.setFont("Helvetica", 11)
    p.drawCentredString(width/2, info_y - 7.5*cm, f"Du {certificat.date_debut.strftime('%d/%m/%Y')} au {certificat.date_fin.strftime('%d/%m/%Y')}")
    
    if certificat.decision == 'Admis' and certificat.mention:
        p.setFillColor(vert)
        p.setFont("Helvetica-Bold", 12)
        mention_texte = f"MENTION : {certificat.get_mention_display()}"
        p.drawCentredString(width/2, info_y - 8.5*cm, mention_texte)
    
    p.setFillColor(black)
    p.setFont("Helvetica-Bold", 10)
    p.drawString(3*cm, 4*cm, f"Numéro de certificat : {certificat.numero_certificat}")
    
    p.setFont("Helvetica", 10)
    p.drawString(3*cm, 3.5*cm, f"Délivré à Yaoundé, le {certificat.date_obtention.strftime('%d/%m/%Y')}")
    
    p.save()
    pdf_content = buffer.getvalue()
    buffer.close()
    
    filename = f"certificat_{certificat.numero_certificat}.pdf"
    response = HttpResponse(pdf_content, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    return response

def creer_certificat(request):
    """Crée un nouveau certificat (gestionnaire et admin)"""
    if not request.user.is_authenticated:
        messages.error(request, 'Vous devez être connecté.')
        return redirect('page_connexion')
    
    if request.user.role not in ['admin', 'gestionnaire']:
        messages.error(request, 'Accès refusé. Seuls les gestionnaires et administrateurs peuvent créer des certificats.')
        return redirect('tableau_de_bord')
    
    if request.method == 'POST':
        citoyen_id = request.POST.get('citoyen')
        formation_id = request.POST.get('formation')
        date_debut = request.POST.get('date_debut')
        date_fin = request.POST.get('date_fin')
        date_obtention = request.POST.get('date_obtention')
        decision = request.POST.get('decision', 'Admis')
        mention = request.POST.get('mention', '')
        
        citoyen = get_object_or_404(Citoyen, id=citoyen_id)
        formation = get_object_or_404(Formation, id=formation_id)
        
        try:
            date_debut_obj = datetime.strptime(date_debut, '%Y-%m-%d').date()
            date_fin_obj = datetime.strptime(date_fin, '%Y-%m-%d').date()
            date_obtention_obj = datetime.strptime(date_obtention, '%Y-%m-%d').date()
            
            if date_fin_obj < date_debut_obj:
                return JsonResponse({
                    'success': False, 
                    'error': 'La date de fin ne peut pas être antérieure à la date de début'
                })
            
            if date_obtention_obj < date_fin_obj:
                return JsonResponse({
                    'success': False, 
                    'error': 'La date d\'obtention ne peut pas être antérieure à la date de fin'
                })
                
        except ValueError:
            return JsonResponse({
                'success': False, 
                'error': 'Format de date invalide. Utilisez le format AAAA-MM-JJ'
            })
        
        # Générer un numéro unique avec UUID
        import uuid as uuid_lib
        unique_id = str(uuid_lib.uuid4())[:8].upper()
        numero = f"CERT-{datetime.now().strftime('%Y%m%d')}-{unique_id}"
        
        try:
            certificat = Certificat(
                citoyen=citoyen,
                formation=formation,
                date_debut=date_debut_obj,
                date_fin=date_fin_obj,
                date_obtention=date_obtention_obj,
                numero_certificat=numero,
                decision=decision,
                mention=mention if decision == 'Admis' else ''
            )
            
            # Valider le modèle
            certificat.full_clean()
            certificat.save()
            
            return JsonResponse({
                'success': True,
                'certificat_id': str(certificat.id),
                'numero_certificat': certificat.numero_certificat
            })
        except ValidationError as e:
            return JsonResponse({
                'success': False,
                'error': str(e.message) if hasattr(e, 'message') else str(e)
            })
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': f'Erreur lors de la création du certificat: {str(e)}'
            })
    
    citoyens = Citoyen.objects.all().order_by('nom', 'prenom')
    formations = Formation.objects.all().order_by('titre')
    
    return render(request, 'certifprojet_app/creer_certificat.html', {
        'citoyens': citoyens,
        'formations': formations
    })

@gestionnaire_required
def ajouter_citoyen(request):
    """Ajoute un nouveau citoyen (gestionnaire et admin)"""
    if request.method == 'POST':
        try:
            nom = request.POST.get('nom')
            prenom = request.POST.get('prenom')
            date_naissance = request.POST.get('date_naissance')
            lieu_naissance = request.POST.get('lieu_naissance')
            sexe = request.POST.get('sexe')
            telephone = request.POST.get('telephone', '')
            email = request.POST.get('email', '')
            numero_cni = request.POST.get('numero_cni')
            
            if not all([nom, prenom, date_naissance, lieu_naissance, sexe, numero_cni]):
                messages.error(request, 'Tous les champs obligatoires doivent être remplis')
                return render(request, 'certifprojet_app/ajouter_citoyen.html')
            
            try:
                date_obj = datetime.strptime(date_naissance, '%Y-%m-%d').date()
            except ValueError:
                messages.error(request, f'Format de date invalide: {date_naissance}. Utilisez le format AAAA-MM-JJ')
                return render(request, 'certifprojet_app/ajouter_citoyen.html')
            
            if Citoyen.objects.filter(numero_cni=numero_cni.strip()).exists():
                messages.error(request, 'Ce numéro CNI existe déjà')
                return render(request, 'certifprojet_app/ajouter_citoyen.html')
            
            citoyen = Citoyen.objects.create(
                nom=nom.strip(),
                prenom=prenom.strip(),
                date_naissance=date_obj,
                lieu_naissance=lieu_naissance.strip(),
                sexe=sexe,
                telephone=telephone.strip(),
                email=email.strip() if email else '',
                numero_cni=numero_cni.strip()
            )
            
            messages.success(request, f'Le citoyen {citoyen.prenom} {citoyen.nom} a été ajouté avec succès!')
            return redirect('liste_citoyens')
            
        except Exception as e:
            messages.error(request, f'Erreur: {str(e)}')
    
    return render(request, 'certifprojet_app/ajouter_citoyen.html')

@gestionnaire_required
def ajouter_formation(request):
    """Ajoute une nouvelle formation (gestionnaire et admin)"""
    if request.method == 'POST':
        titre = request.POST.get('titre')
        description = request.POST.get('description')
        duree_heures = request.POST.get('duree_heures')
        domaine = request.POST.get('domaine')
        
        formation = Formation.objects.create(
            titre=titre,
            description=description,
            duree_heures=duree_heures,
            domaine=domaine
        )
        
        return JsonResponse({
            'success': True,
            'formation_id': str(formation.id),
            'titre': formation.titre
        })
    
    return render(request, 'certifprojet_app/ajouter_formation.html')


def generer_attestation(request, certificat_id):
    """Génère une attestation au format HTML"""
    certificat = get_object_or_404(Certificat, id=certificat_id)
    
    context = {
        'certificat': certificat,
        'citoyen': certificat.citoyen,
        'formation': certificat.formation,
        'numero_certificat': certificat.numero_certificat,
        'decision': certificat.decision,
        'date_debut': certificat.date_debut,
        'date_fin': certificat.date_fin,
        'date_obtention': certificat.date_obtention,
        'mention': certificat.get_mention_display() if certificat.mention else '',
        'session': certificat.session,
        'niveau': certificat.niveau,
        'specialite': certificat.specialite,
    }
    
    return render(request, 'certifprojet_app/attestation_template.html', context)

def telecharger_attestation(request, certificat_id):
    """Télécharge l'attestation au format PDF"""
    certificat = get_object_or_404(Certificat, id=certificat_id)
    
    context = {
        'certificat': certificat,
        'citoyen': certificat.citoyen,
        'formation': certificat.formation,
        'numero_certificat': certificat.numero_certificat,
        'decision': certificat.decision,
        'date_debut': certificat.date_debut,
        'date_fin': certificat.date_fin,
        'date_obtention': certificat.date_obtention,
        'mention': certificat.get_mention_display() if certificat.mention else '',
        'session': certificat.session,
        'niveau': certificat.niveau,
        'specialite': certificat.specialite,
    }
    
    # Rendre le template HTML
    html_content = render_to_string('certifprojet_app/attestation_template.html', context, request=request)
    
    # Retourner le HTML pour affichage
    response = HttpResponse(html_content, content_type='text/html')
    filename = f"attestation_{certificat.citoyen.nom}_{certificat.citoyen.prenom}_{certificat.date_obtention.strftime('%Y%m%d')}.html"
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    
    return response
def supprimer_certificat(request, certificat_id):
    """Supprime un certificat"""
    certificat = get_object_or_404(Certificat, id=certificat_id)
    
    if request.method == 'POST':
        numero_certificat = certificat.numero_certificat
        certificat.delete()
        
        messages.success(request, f'Le certificat N°{numero_certificat} a été supprimé avec succès.')
        return redirect('liste_certificats')
    
    return redirect('liste_certificats')


@gestionnaire_required
def importer_certificats(request):
    """Importe et génère des certificats à partir d'un fichier Excel"""
    if request.method == 'POST' and request.FILES.get('fichier_excel'):
        try:
            import openpyxl
            import os
            from django.conf import settings
            
            fichier = request.FILES['fichier_excel']
            
            # Charger le fichier Excel
            wb = openpyxl.load_workbook(fichier)
            ws = wb.active
            
            # Récupérer les en-têtes
            headers = {}
            for col_num, cell in enumerate(ws[1], 1):
                if cell.value:
                    headers[cell.value.lower().strip()] = col_num
            
            # Vérifier les colonnes requises
            colonnes_requises = ['nom', 'prenom', 'decision', 'formation', 'date_debut', 'date_fin', 'date_obtention', 'mention']
            colonnes_manquantes = [col for col in colonnes_requises if col not in headers]
            
            if colonnes_manquantes:
                return JsonResponse({
                    'success': False,
                    'error': f'Colonnes manquantes: {", ".join(colonnes_manquantes)}'
                })
            
            certificats_crees = 0
            attestations_generees = 0
            certificats_pdf_generes = 0
            erreurs = []
            
            # Créer les dossiers s'ils n'existent pas
            attestations_dir = os.path.join(settings.MEDIA_ROOT, 'attestations')
            certificats_dir = os.path.join(settings.MEDIA_ROOT, 'certificats')
            os.makedirs(attestations_dir, exist_ok=True)
            os.makedirs(certificats_dir, exist_ok=True)
            
            # Parcourir les lignes
            for row_num, row in enumerate(ws.iter_rows(min_row=2, values_only=False), start=2):
                try:
                    # Extraire les données
                    nom = row[headers['nom'] - 1].value
                    prenom = row[headers['prenom'] - 1].value
                    decision = row[headers['decision'] - 1].value
                    formation_titre = row[headers['formation'] - 1].value
                    date_debut_str = row[headers['date_debut'] - 1].value
                    date_fin_str = row[headers['date_fin'] - 1].value
                    date_obtention_str = row[headers['date_obtention'] - 1].value
                    mention = row[headers['mention'] - 1].value
                    
                    # Champs optionnels
                    session = row[headers.get('session', 0) - 1].value if 'session' in headers else None
                    lieu_naissance = row[headers.get('lieu de naissance', 0) - 1].value if 'lieu de naissance' in headers else None
                    niveau = row[headers.get('niveau', 0) - 1].value if 'niveau' in headers else None
                    specialite = row[headers.get('specialité', 0) - 1].value if 'specialité' in headers else None
                    
                    # Vérifier que la décision est "Admis"
                    if decision and str(decision).strip().lower() != 'admis':
                        continue
                    
                    # Vérifier les données obligatoires
                    if not all([nom, prenom, formation_titre, date_debut_str, date_fin_str, date_obtention_str]):
                        erreurs.append(f"Ligne {row_num}: Données incomplètes")
                        continue
                    
                    # Chercher ou créer le citoyen
                    lieu_naissance_citoyen = lieu_naissance if lieu_naissance else 'Non spécifié'
                    citoyen, created = Citoyen.objects.get_or_create(
                        nom=str(nom).strip(),
                        prenom=str(prenom).strip(),
                        defaults={
                            'date_naissance': datetime.strptime('1990-01-01', '%Y-%m-%d').date(),
                            'lieu_naissance': lieu_naissance_citoyen,
                            'sexe': 'M',
                            'numero_cni': f"TEMP-{uuid.uuid4().hex[:10].upper()}"
                        }
                    )
                    
                    # Chercher la formation
                    try:
                        formation = Formation.objects.get(titre__iexact=str(formation_titre).strip())
                    except Formation.DoesNotExist:
                        erreurs.append(f"Ligne {row_num}: Formation '{formation_titre}' non trouvée")
                        continue
                    
                    # Convertir les dates
                    try:
                        if isinstance(date_debut_str, str):
                            date_debut_obj = datetime.strptime(date_debut_str, '%Y-%m-%d').date()
                        else:
                            date_debut_obj = date_debut_str
                        
                        if isinstance(date_fin_str, str):
                            date_fin_obj = datetime.strptime(date_fin_str, '%Y-%m-%d').date()
                        else:
                            date_fin_obj = date_fin_str
                        
                        if isinstance(date_obtention_str, str):
                            date_obtention_obj = datetime.strptime(date_obtention_str, '%Y-%m-%d').date()
                        else:
                            date_obtention_obj = date_obtention_str
                    except (ValueError, TypeError) as e:
                        erreurs.append(f"Ligne {row_num}: Format de date invalide - {str(e)}")
                        continue
                    
                    # Générer le numéro unique
                    import uuid as uuid_lib
                    unique_id = str(uuid_lib.uuid4())[:8].upper()
                    numero = f"CERT-{datetime.now().strftime('%Y%m%d')}-{unique_id}"
                    
                    # Créer le certificat
                    certificat = Certificat(
                        citoyen=citoyen,
                        formation=formation,
                        date_debut=date_debut_obj,
                        date_fin=date_fin_obj,
                        date_obtention=date_obtention_obj,
                        numero_certificat=numero,
                        decision='Admis',
                        mention=str(mention).strip() if mention else 'Satisfaisant',
                        session=str(session).strip() if session else None,
                        niveau=str(niveau).strip() if niveau else None,
                        specialite=str(specialite).strip() if specialite else str(formation_titre).strip()
                    )
                    
                    # Valider et sauvegarder
                    certificat.full_clean()
                    certificat.save()
                    certificats_crees += 1
                    
                    # Générer l'attestation HTML (sera affichée dans le navigateur)
                    attestations_generees += 1
                    
                    # Générer le certificat PDF automatiquement (seulement pour "Admis")
                    if certificat.decision == 'Admis':
                        try:
                            from reportlab.pdfgen import canvas
                            from reportlab.lib.pagesizes import A4
                            from reportlab.lib.units import cm
                            from reportlab.lib.colors import black, Color
                            from io import BytesIO
                            
                            buffer = BytesIO()
                            p = canvas.Canvas(buffer, pagesize=A4)
                            width, height = A4
                            
                            # Couleurs du drapeau camerounais
                            vert = (0.094, 0.545, 0.196)
                            rouge = (0.906, 0.149, 0.255)
                            jaune = (1.0, 0.843, 0.0)
                            
                            # Fond avec bordure décorative
                            p.setStrokeColor(black)
                            p.setLineWidth(3)
                            p.rect(1*cm, 1*cm, width - 2*cm, height - 2*cm)
                            
                            # Bordure intérieure dorée
                            p.setStrokeColor(jaune)
                            p.setLineWidth(1)
                            p.rect(1.2*cm, 1.2*cm, width - 2.4*cm, height - 2.4*cm)
                            
                            # En-tête
                            p.setFillColor(vert)
                            p.setFont("Helvetica-Bold", 14)
                            p.drawCentredString(width/2, height - 3.5*cm, "RÉPUBLIQUE DU CAMEROUN")
                            
                            p.setFillColor(black)
                            p.setFont("Helvetica-Bold", 12)
                            p.drawCentredString(width/2, height - 4*cm, "MINISTÈRE DE L'EMPLOI ET DE LA FORMATION PROFESSIONNELLE")
                            
                            # Ligne de séparation
                            p.setStrokeColor(vert)
                            p.setLineWidth(2)
                            p.line(3*cm, height - 4.5*cm, width - 3*cm, height - 4.5*cm)
                            
                            p.setStrokeColor(jaune)
                            p.setLineWidth(1)
                            p.line(3*cm, height - 4.6*cm, width - 3*cm, height - 4.6*cm)
                            
                            # Titre
                            p.setFillColor(rouge)
                            p.setFont("Helvetica-Bold", 20)
                            type_certif = certificat.formation.get_type_certification_display()
                            p.drawCentredString(width/2, height - 7*cm, type_certif.upper())
                            
                            # Texte principal
                            p.setFillColor(black)
                            p.setFont("Helvetica", 13)
                            texte_intro = "Le Ministère de l'Emploi et de la Formation Professionnelle, par la présente certifie que :"
                            p.drawCentredString(width/2, height - 9.5*cm, texte_intro)
                            
                            # Informations du citoyen
                            info_y = height - 11*cm
                            p.setFont("Helvetica-Bold", 14)
                            p.setFillColor(vert)
                            citoyen_info = f"{certificat.citoyen.prenom.upper()} {certificat.citoyen.nom.upper()}"
                            p.drawCentredString(width/2, info_y, citoyen_info)
                            
                            p.setFont("Helvetica", 11)
                            p.setFillColor(black)
                            p.drawCentredString(width/2, info_y - 0.7*cm, f"Né(e) le {certificat.citoyen.date_naissance.strftime('%d/%m/%Y')} à {certificat.citoyen.lieu_naissance}")
                            p.drawCentredString(width/2, info_y - 1.4*cm, f"Titulaire de la Carte Nationale d'Identité N° : {certificat.citoyen.numero_cni}")
                            
                            # Ligne de séparation
                            p.setStrokeColor(jaune)
                            p.setLineWidth(1)
                            p.line(4*cm, info_y - 2*cm, width - 4*cm, info_y - 2*cm)
                            
                            # Section formation
                            p.setFont("Helvetica-Bold", 12)
                            section_text = "A SUIVI AVEC SUCCÈS LA FORMATION SUIVANTE :"
                            p.setFillColor(rouge)
                            p.drawCentredString(width/2, info_y - 2.8*cm, section_text)
                            
                            p.setFont("Helvetica-Bold", 13)
                            p.setFillColor(black)
                            p.drawCentredString(width/2, info_y - 3.8*cm, certificat.formation.titre.upper())
                            
                            p.setFont("Helvetica", 11)
                            formation_details = [
                                f"Décision : {certificat.decision}",
                                f"Durée : {certificat.formation.duree_heures} heures",
                                f"Domaine : {certificat.formation.domaine}",
                                f"Type : {certificat.formation.get_type_certification_display()}"
                            ]
                            
                            for i, detail in enumerate(formation_details):
                                p.drawCentredString(width/2, info_y - 4.5*cm - i*0.6*cm, detail)
                            
                            # Dates
                            p.setFont("Helvetica", 11)
                            p.drawCentredString(width/2, info_y - 7.5*cm, f"Du {certificat.date_debut.strftime('%d/%m/%Y')} au {certificat.date_fin.strftime('%d/%m/%Y')}")
                            
                            # Mention
                            if certificat.mention:
                                p.setFillColor(vert)
                                p.setFont("Helvetica-Bold", 12)
                                mention_texte = f"MENTION : {certificat.get_mention_display()}"
                                p.drawCentredString(width/2, info_y - 8.5*cm, mention_texte)
                            
                            # Numéro de certificat
                            p.setFillColor(black)
                            p.setFont("Helvetica-Bold", 10)
                            p.drawString(3*cm, 4*cm, f"Numéro de certificat : {certificat.numero_certificat}")
                            
                            # Date de génération
                            p.setFont("Helvetica", 10)
                            p.drawString(3*cm, 3.5*cm, f"Délivré à Yaoundé, le {certificat.date_obtention.strftime('%d/%m/%Y')}")
                            
                            # Signature
                            signature_x = width - 7*cm
                            signature_y = 2*cm
                            
                            p.setStrokeColor(black)
                            p.setLineWidth(1)
                            p.line(signature_x - 1.5*cm, signature_y, signature_x + 3*cm, signature_y)
                            
                            p.setFont("Helvetica", 9)
                            p.drawCentredString(signature_x + 0.75*cm, signature_y - 0.3*cm, "Signature")
                            p.drawCentredString(signature_x + 0.75*cm, signature_y - 0.6*cm, "Ministre/Secrétaire")
                            p.drawCentredString(signature_x + 0.75*cm, signature_y - 0.9*cm, "Autorité Compétente")
                            
                            # Espace pour enseignant
                            enseignant_x = 3*cm
                            p.line(enseignant_x - 0.5*cm, signature_y, enseignant_x + 3*cm, signature_y)
                            p.drawCentredString(enseignant_x + 1.25*cm, signature_y - 0.3*cm, "Signature")
                            p.drawCentredString(enseignant_x + 1.25*cm, signature_y - 0.6*cm, "Enseignant")
                            p.drawCentredString(enseignant_x + 1.25*cm, signature_y - 0.9*cm, "Formateur")
                            
                            # Finaliser le PDF
                            p.save()
                            
                            # Sauvegarder le fichier
                            cert_filename = f"certificat_{certificat.numero_certificat.replace('/', '_')}.pdf"
                            cert_path = os.path.join(certificats_dir, cert_filename)
                            
                            with open(cert_path, 'wb') as f:
                                f.write(buffer.getvalue())
                            
                            buffer.close()
                            certificats_pdf_generes += 1
                            
                        except Exception as e:
                            erreurs.append(f"Ligne {row_num}: Erreur lors de la génération du certificat PDF - {str(e)}")
                    
                except Exception as e:
                    erreurs.append(f"Ligne {row_num}: {str(e)}")
                    continue
            
            return JsonResponse({
                'success': True,
                'certificats_crees': certificats_crees,
                'attestations_generees': attestations_generees,
                'certificats_pdf_generes': certificats_pdf_generes,
                'erreurs': erreurs,
                'message': f'{certificats_crees} certificat(s) créé(s), {certificats_pdf_generes} certificat(s) PDF généré(s) et {attestations_generees} attestation(s) générée(s) avec succès'
            })
        
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': f'Erreur lors du traitement du fichier: {str(e)}'
            })
    
    return render(request, 'certifprojet_app/importer_certificats.html')

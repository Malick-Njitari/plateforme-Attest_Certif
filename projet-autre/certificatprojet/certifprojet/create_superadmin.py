#!/usr/bin/env python
"""
Script pour créer le super administrateur 'supermalick'
Exécutez ce script avec: python create_superadmin.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'certifprojet.settings')
django.setup()

from certifprojet_app.models import Utilisateur

def create_superadmin():
    """Crée le super administrateur supermalick"""
    username = 'supermalick'
    email = 'admin@ministere.cm'
    password = 'Bismilahi'  # À changer après la première connexion
    
    # Vérifier si l'utilisateur existe déjà
    if Utilisateur.objects.filter(username=username).exists():
        print(f"✓ L'utilisateur '{username}' existe déjà.")
        user = Utilisateur.objects.get(username=username)
        print(f"  - Email: {user.email}")
        print(f"  - Rôle: {user.get_role_display()}")
        print(f"  - Statut: {'Actif' if user.est_actif else 'Inactif'}")
        return
    
    # Créer le super administrateur
    user = Utilisateur.objects.create_superuser(
        username=username,
        email=email,
        password=password,
        first_name='Super',
        last_name='Admin',
        role='admin'
    )
    
    print("✓ Super administrateur créé avec succès!")
    print(f"  - Nom d'utilisateur: {username}")
    print(f"  - Email: {email}")
    print(f"  - Mot de passe: {password}")
    print(f"  - Rôle: {user.get_role_display()}")
    print("\n⚠️  IMPORTANT: Changez le mot de passe après la première connexion!")

if __name__ == '__main__':
    create_superadmin()

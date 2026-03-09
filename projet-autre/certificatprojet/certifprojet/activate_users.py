#!/usr/bin/env python
"""
Script pour activer tous les utilisateurs inactifs
Exécutez ce script avec: python activate_users.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'certifprojet.settings')
django.setup()

from certifprojet_app.models import Utilisateur

def activate_all_users():
    """Active tous les utilisateurs inactifs"""
    inactive_users = Utilisateur.objects.filter(est_actif=False)
    
    if not inactive_users.exists():
        print("✓ Tous les utilisateurs sont déjà actifs!")
        return
    
    count = inactive_users.count()
    print(f"Activation de {count} utilisateur(s) inactif(s)...")
    
    for user in inactive_users:
        user.est_actif = True
        user.save()
        print(f"  ✓ {user.username} activé")
    
    print(f"\n✓ {count} utilisateur(s) activé(s) avec succès!")

if __name__ == '__main__':
    activate_all_users()

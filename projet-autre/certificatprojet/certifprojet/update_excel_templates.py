#!/usr/bin/env python
"""
Script pour mettre à jour les fichiers Excel d'exemple avec les nouveaux champs
Ajoute les colonnes: Session, Lieu_Naissance, Niveau, Specialité
"""

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from datetime import datetime, timedelta
import os

def update_excel_file(filepath):
    """Met à jour un fichier Excel avec les nouveaux champs"""
    
    if not os.path.exists(filepath):
        print(f"❌ Fichier non trouvé: {filepath}")
        return False
    
    try:
        # Charger le classeur
        wb = openpyxl.load_workbook(filepath)
        ws = wb.active
        
        # Récupérer les en-têtes actuels
        headers = []
        for cell in ws[1]:
            if cell.value:
                headers.append(cell.value)
        
        print(f"📋 En-têtes actuels: {headers}")
        
        # Nouveaux champs à ajouter
        new_fields = ['Session', 'Lieu_Naissance', 'Niveau', 'Specialité']
        
        # Vérifier quels champs manquent
        missing_fields = [field for field in new_fields if field not in headers]
        
        if not missing_fields:
            print(f"✅ Tous les champs sont déjà présents dans {filepath}")
            return True
        
        print(f"➕ Ajout des champs manquants: {missing_fields}")
        
        # Ajouter les nouveaux en-têtes
        next_col = len(headers) + 1
        for i, field in enumerate(missing_fields):
            ws.cell(row=1, column=next_col + i, value=field)
        
        # Formater les en-têtes
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF")
        
        for col in range(1, next_col + len(missing_fields)):
            cell = ws.cell(row=1, column=col)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal="center", vertical="center")
        
        # Remplir les données d'exemple pour les nouvelles colonnes
        if ws.max_row > 1:
            session_col = next_col if 'Session' in missing_fields else None
            lieu_col = next_col + 1 if 'Lieu_Naissance' in missing_fields else None
            niveau_col = next_col + 2 if 'Niveau' in missing_fields else None
            specialite_col = next_col + 3 if 'Specialité' in missing_fields else None
            
            # Parcourir les lignes de données
            for row in range(2, ws.max_row + 1):
                # Session: dérivée de la date d'obtention
                if session_col:
                    date_obtention = ws.cell(row=row, column=8).value  # Date_Obtention
                    if date_obtention:
                        if isinstance(date_obtention, str):
                            try:
                                date_obj = datetime.strptime(date_obtention, '%Y-%m-%d')
                                session = date_obj.strftime('%B %Y')
                                ws.cell(row=row, column=session_col, value=session)
                            except:
                                ws.cell(row=row, column=session_col, value="Septembre 2025")
                        else:
                            session = date_obtention.strftime('%B %Y')
                            ws.cell(row=row, column=session_col, value=session)
                
                # Lieu_Naissance: exemple
                if lieu_col:
                    ws.cell(row=row, column=lieu_col, value="YAOUNDÉ")
                
                # Niveau: valeur par défaut
                if niveau_col:
                    ws.cell(row=row, column=niveau_col, value="5ème-6ème")
                
                # Specialité: copie de la formation
                if specialite_col:
                    formation = ws.cell(row=row, column=4).value  # Formation
                    ws.cell(row=row, column=specialite_col, value=formation)
        
        # Ajuster la largeur des colonnes
        for col in range(1, ws.max_column + 1):
            ws.column_dimensions[openpyxl.utils.get_column_letter(col)].width = 20
        
        # Sauvegarder le fichier
        wb.save(filepath)
        print(f"✅ Fichier mis à jour avec succès: {filepath}")
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de la mise à jour de {filepath}: {str(e)}")
        return False

def main():
    """Fonction principale"""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.dirname(base_dir)
    
    files_to_update = [
        os.path.join(project_dir, 'exemple_import_certificats.xlsx'),
        os.path.join(project_dir, 'test_import.xlsx'),
    ]
    
    print("=" * 60)
    print("🔄 Mise à jour des fichiers Excel d'exemple")
    print("=" * 60)
    
    success_count = 0
    for filepath in files_to_update:
        print(f"\n📄 Traitement: {os.path.basename(filepath)}")
        if update_excel_file(filepath):
            success_count += 1
    
    print("\n" + "=" * 60)
    print(f"✅ Résumé: {success_count}/{len(files_to_update)} fichiers mis à jour")
    print("=" * 60)

if __name__ == '__main__':
    main()

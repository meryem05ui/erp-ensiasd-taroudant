# erp-ensiasd-taroudant
Projet de fin de module ERP : remplacement des fichiers Excel de scolarité de l'ENSIASD Taroudant par un ERP Odoo 20, avec un service de résumé de cours par intelligence artificielle.

## Contenu du dépôt

- `ensiasd_course_summary/` : module Odoo personnalisé de résumé de cours par IA locale (Ollama). Voir son README pour l'installation et le mode d'emploi.


## Installation rapide du module

1. Odoo 20 : copier `ensiasd_course_summary` dans le dossier `addons`.
2. `pip install pypdf`
3. Installer Ollama et un modèle : `ollama pull gemma3:1b`
4. Redémarrer Odoo, mettre à jour la liste des applications, installer le module.
5. 

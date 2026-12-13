# ENSIASD - Resume de cours par IA (Odoo 20)

Module personnalise du projet ERP ENSIASD Taroudant (Membre 3).
Il ne gere que le resume de cours : la scolarite (etudiants, professeurs, horaires, notes) est geree
avec les modules standard d'Odoo (Contacts, Employes, Calendrier) et importee par la migration.

## Circuit

1. **Professeur** : `Resume IA > Supports de cours > Nouveau`, joint le support (PDF, DOCX, PPTX, image...).
2. **Professeur** : clique sur **Generer le resume IA** (appel a Ollama, resume enregistre, statut *Genere*).
3. **Professeur** : relit et corrige au besoin, puis clique sur **Valider et publier** (statut *Publie*).
4. **Etudiant** : ouvre `Resume IA > Supports de cours` et consulte, en lecture seule, les resumes *Publies*.

Le professeur garde donc le controle total : aucun resume IA n'est visible par les etudiants sans validation.

## Droits (groupes ENSIASD)

| Groupe | Droits sur les supports |
|---|---|
| Etudiant | lecture des supports **publies** uniquement |
| Professeur | creer, lire, modifier, generer, valider/publier |
| Responsable scolarite | tout, y compris supprimer (implique Professeur) |

Les utilisateurs sont affectes aux groupes dans `Reglages > Utilisateurs > ENSIASD`.
Un etudiant doit etre un utilisateur interne pour voir le menu (en production, on passerait par le portail).

## Installation

1. Odoo 20 : copier `ensiasd_course_summary` dans le dossier `addons`.
2. `pip install pypdf` dans le Python d'Odoo.
3. Installer Ollama puis un modele : `ollama pull gemma3:4b`.
4. Redemarrer Odoo, activer le mode developpeur, `Applications > Mettre a jour la liste`, installer le module.
5. `Resume IA > Configuration` : modele (`gemma3:4b`) et adresse (`http://127.0.0.1:11434/api/chat`).

## Methode de resume

Extraction du texte en local (pypdf, lecture XML des DOCX/PPTX/ODT/XLSX), nettoyage des espaces, decoupage en
blocs de 6 000 caracteres, resume de chaque bloc (8 a 12 puces), puis fusion des resumes partiels. Le contexte demande a Ollama est de 8192 tokens (le defaut, 4096, coupait les reponses). Les images sont envoyees
directement a un modele multimodal. Temperature 0,2 et consigne « n'inventez rien » pour limiter les hallucinations.
Le formulaire enregistre le modele utilise, la date et la duree de generation (utile pour l'evaluation).

## Limites connues

- Le texte source est limite a 60 000 caracteres (le formulaire indique « Texte source tronque »).
- Les PDF scannes (images) ne contiennent pas de texte : un OCR serait necessaire.
- Les formules et schemas peuvent etre mal restitues ; la qualite depend du modele et du francais du support.
- Mesure (Intel i5-8365U, 16 Go de RAM, sans GPU, `gemma3:1b`) : environ 40 tokens/s en lecture et 10 a 12 tokens/s en ecriture, soit environ 1 minute par bloc de 6 000 caracteres. Lancez une seule generation a la fois : Ollama traite les demandes une par une.
- La generation est synchrone : sur un petit PC, un cours long peut depasser le delai d'Odoo (`limit_time_real`).
- Un resume IA peut contenir des erreurs : d'ou la validation obligatoire par le professeur.
- Les etudiants voient tous les supports publies, pas seulement ceux de leur filiere (amelioration possible : regle par filiere).

# DecLiq — Logiciel de Contrôle Banc Microfluidique

Plateforme d'automatisation fluidique pour l'étude de la décontamination par ménisque liquide/air (LIPhy / CNRS).

## Matériel piloté
- Contrôleur de vannes : LabSmith EIB200 (via liaison série USB)
- Vannes : 8x AV201 (3-voies) + 1x AV801 (sélecteur 8-ports) sur manifolds 4VM02
- Pousse-seringues : 2x KD Scientific Legato 110

## Téléchargement (Windows)

**[Télécharger la dernière version de DecLiq](https://github.com/gurazliphy/decliq---microfluidic-platform-control/releases/latest)**

1. Dans la section **Assets**, cliquez sur le fichier `DecLiq_..._Windows.zip` (ne téléchargez pas *Source code*).
2. Faites clic droit → **Extraire tout** sur votre PC (ne lancez pas le `.exe` directement depuis l'intérieur du `.zip`).
3. Ouvrez le dossier extrait et lancez `DecLiq.exe`.
   *(Si Windows affiche un écran bleu « Windows a protégé votre ordinateur », cliquez sur **Informations complémentaires** puis **Exécuter quand même** : c'est normal pour un exécutable interne non signé.)*

## Installation
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python frontend_gui.py



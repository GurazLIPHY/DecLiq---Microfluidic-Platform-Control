# DecLiq — Logiciel de Contrôle Banc Microfluidique

Plateforme d'automatisation fluidique pour l'étude de la décontamination par ménisque liquide/air (LIPhy / CNRS).

## Matériel piloté
- Contrôleur de vannes : LabSmith EIB200 (via liaison série USB)
- Vannes : 8x AV201 (3-voies) + 1x AV801 (sélecteur 8-ports) sur manifolds 4VM02
- Pousse-seringues : 2x KD Scientific Legato 110

## Téléchargement et installation (Windows)

**[Télécharger la dernière version de DecLiq](https://github.com/gurazliphy/decliq---microfluidic-platform-control/releases/latest)**

1. Dans la section **Assets**, téléchargez `DecLiq_..._Windows.zip` (ne téléchargez pas *Source code*).
2. Faites un clic droit sur l'archive → **Extraire tout** sur votre PC (ne lancez pas l'application depuis l'intérieur du `.zip`).
3. **Pilote USB (à faire une seule fois sur un nouveau PC) :** ouvrez le sous-dossier `Driver_USB_CP210x` et exécutez `CP210xVCPInstaller_x64.exe` pour que Windows reconnaisse le contrôleur LabSmith EIB200 (`COMx`). *(Lien officiel en secours : [Silicon Labs CP210x VCP Drivers](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers))*
4. Lancez `DecLiq.exe`. *(Si Windows affiche l'écran « Windows a protégé votre ordinateur », cliquez sur **Informations complémentaires** → **Exécuter quand même**.)*

## Installation
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python frontend_gui.py



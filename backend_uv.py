"""
backend_uv.py - Module de pilotage pour l'insolation UV (Décontamination).
Conçu pour s'intégrer de manière asynchrone dans l'architecture DecLiq.
Communique avec le firmware C++ du contrôleur matériel via liaison série.
"""
from PyQt6.QtCore import QObject, pyqtSignal, QTimer
import serial

class BackendUV(QObject):
    # Signaux pour communiquer avec l'interface graphique sans la bloquer
    etat_uv_modifie = pyqtSignal(dict)  # Émet un dictionnaire de l'état actuel
    log_msg = pyqtSignal(str)           # Envoi de messages à la console IHM

    def __init__(self, port=None):
        super().__init__()
        self.port = port
        self.connecte = False
        self.en_insolation = False
        self.puissance = 0.0  # Puissance d'insolation en %
        self.serial_conn = None

    def connecter(self, port: str):
        """
        Établit la liaison série avec le driver LED UV (ex: Arduino).
        """
        try:
            # Timeout court pour ne pas figer le thread en cas d'erreur
            self.serial_conn = serial.Serial(port, 115200, timeout=0.1)
            self.connecte = True
            self.port = port
            self.log_msg.emit(f"🔆 Module UV connecté sur {port}.")
            self._notifier_etat()
        except Exception as e:
            self.log_msg.emit(f"❌ Erreur connexion UV : {e}")
            self.connecte = False

    def insoler(self, duree_sec: float, puissance: float = 100.0):
        """
        Lance une séquence d'insolation minutée.
        La coupure est gérée de manière asynchrone via un QTimer.
        """
        if not self.connecte:
            self.log_msg.emit("⚠️ Impossible d'insoler : UV non connecté.")
            return
        
        self.puissance = puissance
        self.en_insolation = True
        
        # Envoi de la commande matérielle (à adapter selon le protocole de l'Arduino)
        # self.serial_conn.write(f"UV_ON:{puissance}\n".encode())
        
        self.log_msg.emit(f"☢️ Début insolation UV ({puissance}%) pour {duree_sec}s.")
        self._notifier_etat()

        # Arme un timer non-bloquant pour éteindre la LED à la fin du temps imparti
        QTimer.singleShot(int(duree_sec * 1000), self.stopper)

    def stopper(self):
        """Coupe immédiatement l'émission UV."""
        if self.en_insolation:
            self.en_insolation = False
            self.puissance = 0.0
            
            # Commande d'extinction matérielle
            # self.serial_conn.write(b"UV_OFF\n")
            
            self.log_msg.emit("⏹️ Arrêt de l'insolation UV.")
            self._notifier_etat()

    def _notifier_etat(self):
        """Diffuse le statut actuel à l'IHM et au synoptique."""
        self.etat_uv_modifie.emit({
            "connecte": self.connecte,
            "en_insolation": self.en_insolation,
            "puissance": self.puissance,
            "port": self.port
        })
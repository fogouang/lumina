"""
Canal par lequel un utilisateur a connu la plateforme.
Saisi à l'inscription, sert à mesurer les clients par canal.
"""

import enum


class AcquisitionSource(str, enum.Enum):
    FACEBOOK = "facebook"
    TIKTOK = "tiktok"
    GOOGLE = "google"
    WHATSAPP = "whatsapp"
    AMBASSADEUR = "ambassadeur"
    CENTRE = "centre"
    AUTRE = "autre"
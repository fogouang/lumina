"""
Chargement des fiches de remise à niveau (fichiers JSON du dossier content/).
Ajouter une fiche = déposer son fichier JSON puis redémarrer le backend.
"""

import json
from functools import lru_cache
from pathlib import Path

CONTENT_DIR = Path(__file__).parent / "content"

# Ordre d'affichage des familles
FAMILIES: dict[str, str] = {
    "verbes": "Verbes et temps",
    "accords": "Accords",
    "pronoms": "Pronoms",
    "petits_mots": "Petits mots",
    "orthographe": "Orthographe et ponctuation",
    "style": "Style et registre",
}


@lru_cache
def load_lessons() -> dict[str, dict]:
    lessons: dict[str, dict] = {}
    for path in sorted(CONTENT_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        lessons[data["notion"]] = data
    return lessons
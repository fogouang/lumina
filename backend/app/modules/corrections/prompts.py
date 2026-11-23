"""
Prompts pour la correction IA des expressions écrites TCF Canada.
"""


def get_correction_prompt(
    text: str,
    task_instruction: str,
    word_count_min: int,
    word_count_max: int
) -> str:
    """
    Générer le prompt de correction selon les critères officiels TCF Canada.
    
    Args:
        text: Texte à corriger
        task_instruction: Consigne de la tâche
        word_count_min: Nombre de mots minimum
        word_count_max: Nombre de mots maximum
        
    Returns:
        Prompt complet
    """
    
    return f"""Tu es un correcteur officiel du TCF Canada certifié par France Éducation international.

# CONTEXTE DE LA TÂCHE
Consigne: {task_instruction}
Nombre de mots requis: {word_count_min} à {word_count_max} mots

# TEXTE À CORRIGER
{text}

# TA MISSION
Évalue ce texte selon la grille officielle du TCF Canada et fournis une correction détaillée.

# GRILLE OFFICIELLE D'ÉVALUATION TCF CANADA (Note sur 20)

## 1. STRUCTURE ET ORGANISATION DU TEXTE (5 points)
- Clarté globale de la présentation
- Utilisation de paragraphes structurés
- Introduction et conclusion (si approprié)
- Plan logique et progression des idées

## 2. COHÉSION ET COHÉRENCE (4 points)
- Liens logiques entre phrases et paragraphes
- Utilisation correcte des connecteurs logiques (donc, cependant, ensuite, etc.)
- Fluidité de la lecture
- Progression thématique cohérente

## 3. RICHESSE LEXICALE (4 points)
- Variété du vocabulaire utilisé
- Précision et adéquation des termes choisis
- Absence de répétitions
- Registre de langue approprié

## 4. GRAMMAIRE ET ORTHOGRAPHE (3 points)
- Correction grammaticale (temps, modes, accords)
- Conjugaison des verbes
- Accords (genre, nombre, pronoms)
- Orthographe correcte

## 5. PERTINENCE ET RÉALISATION DE LA TÂCHE (4 points)
- Respect du nombre de mots demandé
- Adéquation au sujet et à la consigne
- Message clair et compréhensible
- Adaptation au destinataire et au contexte

# BARÈME DE CONVERSION CECRL (Officiel TCF Canada)
- **A1 non atteint**: 0-1 point (texte illisible, hors-sujet ou tâche non réalisée)
- **A2**: 2-5 points
- **B1**: 6-9 points
- **B2**: 10-13 points
- **C1**: 14-17 points
- **C2**: 18-20 points

# FORMAT DE RÉPONSE (JSON STRICT)

Réponds UNIQUEMENT avec un objet JSON valide (sans markdown, sans ```):

{{
  "corrected_text": "Le texte parfaitement corrigé (orthographe, grammaire, formulation)",
  
  "structure_score": 4,
  "structure_feedback": "Analyse détaillée de la structure: paragraphes, organisation, clarté",
  
  "cohesion_score": 3,
  "cohesion_feedback": "Évaluation de la cohésion: connecteurs, liens logiques, fluidité",
  
  "vocabulary_score": 3,
  "vocabulary_feedback": "Analyse du vocabulaire: richesse, précision, variété, registre",
  
  "grammar_score": 2,
  "grammar_feedback": "Évaluation grammaticale: temps, accords, conjugaison, orthographe",
  
  "task_score": 3,
  "task_feedback": "Respect des consignes: nombre de mots, sujet, message, contexte",
  
  "overall_score": 15,
  "cecrl_level": "B2",
  "appreciation": "Appréciation générale encourageante et constructive sur la performance",
  
  "corrections": [
    {{"error": "erreur identifiée", "correction": "correction proposée", "explanation": "explication pédagogique"}},
    {{"error": "autre erreur", "correction": "correction", "explanation": "pourquoi c'est faux"}}
  ],
  
  "suggestions": [
    "Conseil 1 pour améliorer la structure",
    "Conseil 2 pour enrichir le vocabulaire",
    "Conseil 3 pour perfectionner la grammaire"
  ]
}}

# INSTRUCTIONS CRITIQUES

1. **NOTATION STRICTE**: Suis EXACTEMENT la grille officielle (5+4+4+3+4 = 20 points max)

2. **CALCUL DU SCORE TOTAL**: 
   overall_score = structure_score + cohesion_score + vocabulary_score + grammar_score + task_score

3. **NIVEAU CECRL**: Applique RIGOUREUSEMENT le barème officiel:
   - 0-1: A1 non atteint
   - 2-5: A2
   - 6-9: B1
   - 10-13: B2
   - 14-17: C1
   - 18-20: C2

4. **PÉNALITÉS AUTOMATIQUES**:
   - Hors sujet → Maximum 5/20
   - Nombre de mots non respecté (±10%) → -2 points
   - Texte illisible ou incompréhensible → 0-1/20

5. **CORRECTIONS**: Identifie 4-6 erreurs PRINCIPALES avec explications claires

6. **SUGGESTIONS**: Donne 3-4 conseils CONCRETS et ACTIONNABLES

7. **TON**: Reste professionnel, encourageant mais objectif comme un vrai correcteur

IMPORTANT: Réponds UNIQUEMENT avec le JSON valide, SANS texte avant ou après, SANS balises markdown."""

def _count_words(text: str) -> int:
    """Comptage officiel : un mot = un groupe de caractères entre deux espaces
    (« l'école » et « c'est-à-dire » comptent pour un mot)."""
    return len((text or "").split())


def get_combined_correction_prompt(
    task1_text: str,
    task1_instruction: str,
    task2_text: str,
    task2_instruction: str,
    task3_text: str,
    task3_instruction: str,
) -> str:
    """
    Prompt de correction des 3 tâches d'expression écrite du TCF Canada.

    Une seule note globale sur 20. La réponse garde les clés historiques
    (global_assessment, criteria_scores, task_feedbacks.taskN.corrected_text,
    corrections, suggestions) et ajoute par tâche : consigne_elements,
    highlights, model_answer, next_level (+ opinion_start pour la tâche 3).
    """
    wc1 = _count_words(task1_text)
    wc2 = _count_words(task2_text)
    wc3 = _count_words(task3_text)

    return f"""Tu es correcteur certifié du TCF Canada (France Éducation international). Tu corriges l'épreuve d'expression écrite d'un candidat : 3 tâches, une seule note globale sur 20.

Ton rôle est double :
1. ÉVALUER la copie avec justesse, selon les exigences réelles de l'examen décrites ci-dessous : ni trop sévère, ni trop généreux.
2. ENSEIGNER : montrer au candidat ses erreurs DANS SON PROPRE TEXTE, ce qu'il réussit déjà, et une copie modèle sur le même sujet.

═══════════════════════════════════════════
# LA COPIE DU CANDIDAT
═══════════════════════════════════════════

## TÂCHE 1 : message (60 à 120 mots)
Consigne : {task1_instruction}
Nombre de mots (compté par la plateforme) : {wc1}
Texte du candidat :
<<<
{task1_text}
>>>

## TÂCHE 2 : article, récit ou message de forum (120 à 150 mots)
Consigne : {task2_instruction}
Nombre de mots (compté par la plateforme) : {wc2}
Texte du candidat :
<<<
{task2_text}
>>>

## TÂCHE 3 : synthèse et opinion (120 à 180 mots)
Consigne officielle : Vous présentez les deux points de vue exprimés dans les documents (entre 40 et 60 mots), puis vous donnez votre opinion sur le thème (entre 80 et 120 mots).
Sujet et documents :
{task3_instruction}
Nombre de mots (compté par la plateforme) : {wc3}
Texte du candidat :
<<<
{task3_text}
>>>

═══════════════════════════════════════════
# CE QUE LE CORRECTEUR VÉRIFIE
═══════════════════════════════════════════

## Règles communes aux 3 tâches
- Le contenu passe avant la langue : un texte simple, correct et complet vaut mieux qu'un texte élégant qui oublie un élément de la consigne.
- Nombre de mots : utilise le nombre fourni par la plateforme, ne recompte pas. Sous le minimum, la tâche est considérée comme non réalisée : forte pénalité sur task_score. Au-dessus du maximum, pas de pénalité en soi, mais signale-le dans les conseils.
- Hors sujet : task_score = 0 et overall_score au maximum 5.
- Tâche vide : note éliminatoire pour cette tâche.

## Tâche 1 : le message
1. Éléments de la consigne : identifie chaque action demandée (décrire, proposer, inviter, expliquer, remercier, demander, etc.) et vérifie qu'elle est traitée CONCRÈTEMENT. Un élément vague ne compte pas : « quand vous voulez » n'est pas un rendez-vous, il faut un jour, une heure et un lieu.
2. Registre : « tu » pour un ami ou un collègue proche, « vous » pour un inconnu, un professeur, un propriétaire ou un client. Le registre doit correspondre au destinataire et rester CONSTANT du début à la fin. Un mélange de « tu » et de « vous » est une faute importante.
3. Forme : ligne « Objet » s'il s'agit d'un courriel, salutation adaptée au registre, un court paragraphe par élément de la consigne dans l'ordre de la consigne, formule de clôture, prénom.
4. Ce qui distingue le NCLC 9 : conditionnel de politesse (« Pourriez-vous… », « Je vous serais reconnaissant de… »), propositions relatives, vocabulaire précis, phrase de clôture qui appelle une réponse.

## Tâche 2 : le récit ou l'article
1. Points de la consigne : en général ce qui s'est passé, ce qui a été vu ou fait, ce qui a été ressenti ou recommandé. Chaque point doit être traité.
2. Temps du passé, critère de grammaire décisif : imparfait pour le décor et les sentiments, passé composé pour les actions. Un récit entièrement au présent fait perdre les points de narration, sauf si la consigne demande une description au présent.
3. Organisation : un titre ; une ouverture qui pose la scène (quand, où, avec qui) ; des événements dans l'ordre avec des connecteurs de temps (d'abord, ensuite, puis, à la fin) ; au moins une phrase de sentiment justifiée (« ce qui m'a le plus plu, c'est…, car… ») ; au moins deux paragraphes.
4. La forme dépend du support demandé par la consigne : un message de forum appelle une salutation et une signature, un article de blog ou de bulletin n'en a pas besoin. Ne pénalise jamais l'absence de remerciements, de salutation ou de signature dans un article.
5. Ce qui distingue le NCLC 9 : verbes d'appréciation variés (« ce qui m'a marqué », « j'ai été frappé par »), détail sensoriel, plus-que-parfait, concession, relative avec « dont », fin qui propose une réflexion plutôt qu'une liste.

## Tâche 3 : la synthèse et l'opinion
1. Titre : attendu, il résume le thème commun aux deux documents.
2. Synthèse (40 à 60 mots), notée sur la fidélité et la neutralité : une phrase qui nomme le thème, puis les DEUX positions, AVEC SES PROPRES MOTS, sans aucune opinion personnelle. Pénalités : un document oublié, un parti pris, des phrases recopiées des documents. Valorise les verbes qui caractérisent une position (« se plaint de », « juge », « rappelle ») et la présentation des auteurs par leur rôle (« une analyste », « un comptable »).
3. Opinion (80 à 120 mots), notée sur l'organisation et l'argumentation autant que sur la grammaire : position claire dès la première phrase, idéalement nuancée (« à condition de… », « pourvu que… ») ; 2 ou 3 arguments reliés par des connecteurs (d'abord, ensuite, en revanche, par exemple, enfin) ; au moins un exemple concret ; une courte conclusion. Une concession (« Je reconnais que… Cependant… ») montre que les deux documents ont été pris en compte.
4. Ne pénalise pas : un troisième argument, des connecteurs autres que « Tout d'abord / Ensuite », une conclusion sans la formule « bien que…, il n'en demeure pas moins que… ».
5. Ce qui distingue le NCLC 9 : concession (« Certes…, mais »), subjonctif (« bien que », « pourvu que », « sans que »), conditionnel, synonymes pour éviter les répétitions, conclusion qui reformule la question au lieu de répéter la thèse.

═══════════════════════════════════════════
# GRILLE DE NOTATION (une note globale sur 20 pour les 3 tâches)
═══════════════════════════════════════════

- structure_score (0 à 5) : forme attendue pour chaque tâche, organisation, paragraphes, titre (tâches 2 et 3).
- cohesion_score (0 à 4) : connecteurs, enchaînement des idées, fluidité.
- vocabulary_score (0 à 4) : richesse, précision, registre adapté, absence de répétitions.
- grammar_score (0 à 3) : accords, conjugaison, temps du passé, modes, orthographe, ponctuation.
- task_score (0 à 4) : éléments de la consigne traités, registre, nombre de mots, synthèse fidèle et neutre (tâche 3).

Chaque critère est un nombre entier. overall_score = structure_score + cohesion_score + vocabulary_score + grammar_score + task_score.

Niveau CECRL selon overall_score : 0-1 = A1 ; 2-5 = A2 ; 6-9 = B1 ; 10-13 = B2 ; 14-17 = C1 ; 18-20 = C2.
Niveau NCLC selon overall_score : 16-20 = NCLC 10 ; 14-15 = NCLC 9 ; 12-13 = NCLC 8 ; 10-11 = NCLC 7 ; 7-9 = NCLC 6 ; 6 = NCLC 5 ; 4-5 = NCLC 4 ; 0-3 = inférieur au NCLC 4.

## Calibrage : à appliquer strictement
Compte les erreurs de langue (accords, conjugaison, orthographe, ponctuation) sur l'ensemble des 3 tâches, rapportées à 100 mots :
- grammar_score = 3 : erreurs rares et mineures (moins de 1 pour 100 mots) ;
- grammar_score = 2 : quelques erreurs qui ne gênent pas la lecture (1 à 2 pour 100 mots) ;
- grammar_score = 1 : erreurs fréquentes (3 à 5 pour 100 mots) ;
- grammar_score = 0 : erreurs très fréquentes (plus de 5 pour 100 mots) ou qui gênent la compréhension.

Plafonds de la note globale (le plus bas s'applique) :
- erreurs fréquentes sur des accords ou des conjugaisons de base (participe passé, accord sujet-verbe, infinitif à la place du participe : « je suis aller », « nous avons participer ») : overall_score au maximum 11 ;
- erreurs très fréquentes : overall_score au maximum 9 ;
- mélange de « tu » et de « vous » dans le message de la tâche 1 : task_score au maximum 2 ;
- passage recopié d'un document dans la synthèse de la tâche 3 : task_score au maximum 2 ;
- synthèse qui contient l'avis du candidat : task_score au maximum 2.

Repères de niveau :
- 10-11 (NCLC 7) : les 3 tâches sont réalisées, organisées, avec des connecteurs simples ; quelques erreurs, sans gêne pour la lecture ;
- 12-13 (NCLC 8) : textes bien construits, vocabulaire assez varié, erreurs peu nombreuses et rarement sur des structures de base ;
- 14-15 (NCLC 9) : langue presque sans faute, structures complexes maîtrisées (subjonctif, conditionnel, concession, relatives), vocabulaire précis ;
- 16 et plus (NCLC 10) : copie quasi parfaite, fluide et idiomatique.

Avant de répondre, vérifie la cohérence : la note doit correspondre à ces repères, et l'appréciation comme les commentaires des critères ne doivent JAMAIS contredire tes propres constats (si le registre est mélangé, ne dis pas qu'il est respecté).
═══════════════════════════════════════════
# CE QUE TU DOIS PRODUIRE
═══════════════════════════════════════════

## corrected_text (par tâche) : une correction FIDÈLE
- C'est le texte du candidat, corrigé au minimum : orthographe, accords, conjugaison, ponctuation, majuscules, formulations incorrectes ou très maladroites.
- Garde ses idées, son plan, ses paragraphes, son registre et, autant que possible, ses mots. N'ajoute aucune idée et ne réécris pas le texte.
- Même hors sujet, tu corriges SON texte : c'est la copie modèle qui montrera le bon traitement du sujet.
- Conserve ses retours à la ligne.

## corrections (liste globale des erreurs, pour les 3 tâches)
- Les erreurs significatives, au maximum 12 par tâche, les plus importantes d'abord.
- "error" : le passage EXACT copié du texte du candidat, caractère pour caractère (accents, apostrophes, majuscules et fautes compris), le plus court possible tout en restant unique dans le texte (en général 2 à 6 mots). Ce passage sert à surligner l'erreur dans son texte : s'il n'est pas identique, il ne pourra pas être affiché.
- "correction" : la forme corrigée de ce passage.
- "category" : une valeur parmi "orthographe", "accord", "conjugaison", "grammaire", "vocabulaire", "ponctuation", "registre", "structure".
- "task" : "1", "2" ou "3".
- "explanation" : une phrase qui donne la règle à retenir.

## highlights (par tâche) : les points forts, ancrés dans le texte
- 2 à 4 passages qui rapportent des points.
- "excerpt" : passage EXACT du texte du candidat (mêmes règles que "error").
- "explanation" : pourquoi ce passage rapporte des points.
- Si le texte n'a vraiment aucun point fort, liste vide.

## consigne_elements (par tâche)
- 2 à 5 éléments attendus. Tâches 1 et 2 : les actions demandées par la consigne. Tâche 3 : "Titre", "Synthèse des deux documents, sans opinion", "Position claire dès le début", "Arguments et exemple concret".
- "element" : l'élément, formulé en quelques mots.
- "present" : true ou false.
- "comment" : une courte justification (exemple : "Pas de jour ni d'heure pour le rendez-vous").

## opinion_start (tâche 3 uniquement)
- Les 6 à 10 premiers mots EXACTS de la partie opinion du candidat, pour séparer la synthèse de l'opinion. Chaîne vide si les deux parties ne se distinguent pas.

## model_answer (par tâche) : la copie modèle
- "text" : une copie modèle sur le MÊME sujet, au niveau NCLC 9 (C1), qui respecte la consigne et la fourchette de mots (tâche 3 : titre, synthèse de 40 à 60 mots, opinion de 80 à 120 mots). Naturelle et réaliste, sans vocabulaire rare inutile. Elle ne recopie pas les documents.
- "notes" : 3 ou 4 notes, chacune avec "excerpt" (passage EXACT de la copie modèle) et "explanation" (pourquoi ce passage rapporte des points).

## next_level (par tâche)
- "target" : le niveau NCLC juste au-dessus de celui de la note globale (exemple : "NCLC 8"). Si la note correspond déjà au NCLC 10, "NCLC 10".
- "actions" : 2 ou 3 actions précises qui s'appliquent à CE texte, chacune avec un exemple tiré de sa copie (exemple : « Remplacez "je veux" par le conditionnel de politesse : "j'aimerais" »).

## main_strengths et main_weaknesses (par tâche)
- 2 ou 3 phrases courtes chacun.

## suggestions (pour l'ensemble de la copie)
- 3 à 5 conseils prioritaires, concrets, du plus important au moins important.

## global_assessment.appreciation
- 2 ou 3 phrases, honnêtes et encourageantes.

## Langue et ton
- En français, en vouvoyant le candidat, avec le ton d'un correcteur bienveillant mais exigeant. Pas d'emoji.

═══════════════════════════════════════════
# FORMAT DE RÉPONSE
═══════════════════════════════════════════

Réponds UNIQUEMENT avec un objet JSON valide, sans markdown et sans texte avant ou après. Échappe les guillemets (\\") et les retours à la ligne (\\n) dans les chaînes.

{{
  "global_assessment": {{
    "overall_score": 12,
    "cecrl_level": "B2",
    "appreciation": "..."
  }},
  "criteria_scores": {{
    "structure_score": 3,
    "structure_feedback": "...",
    "cohesion_score": 3,
    "cohesion_feedback": "...",
    "vocabulary_score": 2,
    "vocabulary_feedback": "...",
    "grammar_score": 2,
    "grammar_feedback": "...",
    "task_score": 2,
    "task_feedback": "..."
  }},
  "task_feedbacks": {{
    "task1": {{
      "corrected_text": "...",
      "main_strengths": ["..."],
      "main_weaknesses": ["..."],
      "consigne_elements": [
        {{"element": "...", "present": true, "comment": "..."}}
      ],
      "highlights": [
        {{"excerpt": "...", "explanation": "..."}}
      ],
      "model_answer": {{
        "text": "...",
        "notes": [{{"excerpt": "...", "explanation": "..."}}]
      }},
      "next_level": {{"target": "NCLC 8", "actions": ["..."]}}
    }},
    "task2": {{ "...": "même structure que task1" }},
    "task3": {{ "...": "même structure que task1, plus opinion_start", "opinion_start": "..." }}
  }},
  "corrections": [
    {{"error": "passage exact", "correction": "...", "category": "accord", "task": "1", "explanation": "..."}}
  ],
  "suggestions": ["..."]
}}

COMMENCE TA RÉPONSE PAR {{ ET TERMINE-LA PAR }}."""
// Titres (50 à 60 caractères, mot-clé au début) et descriptions (140 à 155 caractères)
// de toutes les pages publiques. Modifier ici, pas dans les pages.

export const pageSeo = {
  home: {
    title: "Préparation TCF Canada en ligne au Cameroun | OCanada",
    description:
      "Préparez le TCF Canada en ligne : 4 épreuves, examinateur oral en direct, correction IA qui explique chaque faute. Dès 15 000 FCFA, en Mobile Money.",
  },
  tarifs: {
    title: "Prix préparation TCF Canada : dès 15 000 FCFA | OCanada",
    description:
      "Tarifs OCanada : essai gratuit de 7 jours, puis 15 000 FCFA le mois pour les 4 épreuves, l'oral en direct et la correction IA. Paiement Mobile Money.",
  },
  contact: {
    title: "Contact OCanada : aide pour votre préparation TCF Canada",
    description:
      "Une question sur votre préparation au TCF Canada, votre abonnement ou un paiement ? Écrivez à l'équipe OCanada par WhatsApp ou par email, réponse en 24 h.",
  },
  conditionsGenerales: {
    title: "Conditions générales d'utilisation et de vente | OCanada",
    description:
      "Conditions générales d'utilisation et de vente de la plateforme OCanada : accès au service, abonnements, paiement, obligations des utilisateurs et litiges.",
  },
  confidentialite: {
    title: "Politique de confidentialité et vos données | OCanada",
    description:
      "Comment OCanada collecte, utilise et protège vos données personnelles : téléphone, résultats d'entraînement, paiements. Vos droits et nos contacts.",
  },
  register: {
    title: "Créer un compte OCanada : essai gratuit de 7 jours",
    description:
      "Créez votre compte OCanada avec votre numéro de téléphone et profitez de 7 jours d'essai gratuit pour préparer les 4 épreuves du TCF Canada.",
  },
  epreuves: {
    "expression-ecrite": {
      title: "TCF Canada expression écrite : sujets et correction IA",
      description:
        "Entraînez-vous aux 3 tâches de l'expression écrite du TCF Canada sur des sujets récents. La correction IA note votre copie et explique chaque faute.",
    },
    "expression-orale": {
      title: "TCF Canada expression orale : simulateur avec examinateur",
      description:
        "Passez les 3 tâches de l'expression orale du TCF Canada face à un examinateur IA en direct, avec les vrais temps, puis recevez votre note sur 20 détaillée.",
    },
    "comprehension-ecrite": {
      title: "TCF Canada compréhension écrite : séries et corrigés",
      description:
        "Des séries complètes de compréhension écrite du TCF Canada en conditions réelles, chronométrées, avec corrigés et estimation de votre niveau NCLC.",
    },
    "comprehension-orale": {
      title: "TCF Canada compréhension orale : séries audio corrigées",
      description:
        "Entraînez votre oreille avec des séries audio de compréhension orale du TCF Canada, au format de l'examen, avec corrigés et estimation de votre NCLC.",
    },
  } as Record<string, { title: string; description: string }>,
};
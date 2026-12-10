// Contenu de la page d'accueil (landing). Modifier les textes ici, pas dans les composants.
// Les blocs vides (témoignages) ne s'affichent pas.

export const landing = {
  hero: {
    eyebrow: "Préparation TCF Canada",
    titleStart: "Comprenez enfin pourquoi vous bloquez à",
    titleHighlight: "13/20",
    titleEnd: "en expression écrite",
    subtitle:
      "Une préparation complète aux 4 épreuves : la correction vous montre la règle derrière chaque faute, et l'examinateur oral en direct est inclus. Dès 15 000 FCFA par mois.",
    reassurance: "3 sujets offerts, sans paiement",
    chips: [
      { icon: "pi pi-microphone", label: "Examinateur oral inclus" },
      { icon: "pi pi-mobile", label: "Paiement Mobile Money" },
      { icon: "pi pi-tag", label: "Dès 15 000 FCFA / mois" },
    ],
  },

  probleme: {
    eyebrow: "Le problème",
    title: "Une note ne vous dit pas pourquoi",
    subtitle:
      "Beaucoup de candidats reviennent du TCF Canada avec 13/20 en expression écrite. Pas par manque de travail, mais parce que personne ne leur a montré ce qui n'allait pas.",
    pains: [
      "Vous rendez un texte, vous recevez une note, et c'est tout.",
      "Vous refaites les mêmes fautes sans savoir lesquelles.",
      "Les corrigés donnent la bonne réponse, jamais la règle.",
      "Vous révisez la grammaire au hasard, sans savoir par où commencer.",
    ],
    answer:
      "Avec OCanada, chaque faute a un nom, une explication et une leçon pour la corriger.",
  },

  demo: {
    eyebrow: "La correction OCanada",
    title: "Voyez exactement ce qui vous coûte des points",
    subtitle: "Un exemple réel de correction d'une tâche 1.",
    image: {
      src: "/images/demo-correction.webp",
      alt: "Correction OCanada d'une tâche 1 : la copie de l'élève est annotée, chaque faute est surlignée, la notion de grammaire est nommée et expliquée à droite",
      width: 1400,
      height: 832,
    },
    secondImage: {
      src: "/images/demo-points-faibles.webp",
      alt: "Bloc Vos points faibles : les notions où l'élève fait le plus de fautes, avec un bouton pour travailler la leçon correspondante",
      width: 1400,
      height: 337,
    },
    points: [
      {
        icon: "pi pi-pencil",
        title: "Votre copie annotée",
        desc: "Chaque faute est surlignée dans votre propre texte, avec la copie corrigée et une copie modèle.",
      },
      {
        icon: "pi pi-bookmark",
        title: "La notion nommée",
        desc: "Accord du participe passé, pronoms COD et COI, subjonctif : vous savez quelle règle vous avez ratée et pourquoi.",
      },
      {
        icon: "pi pi-book",
        title: "La leçon qui corrige",
        desc: "Un clic sur « Revoir la leçon » ouvre la fiche : la règle, le piège, l'astuce et 5 exercices.",
      },
    ],
  },

  inclus: {
    eyebrow: "Ce qui est inclus",
    title: "Tout pour préparer les 4 épreuves",
    subtitle: "Tout est inclus, sans recharge ni option payante.",
    epreuves: [
      {
        label: "Compréhension orale",
        icon: "pi pi-headphones",
        to: "/epreuve/comprehension-orale",
      },
      {
        label: "Compréhension écrite",
        icon: "pi pi-book",
        to: "/epreuve/comprehension-ecrite",
      },
      {
        label: "Expression orale",
        icon: "pi pi-microphone",
        to: "/epreuve/expression-orale",
      },
      {
        label: "Expression écrite",
        icon: "pi pi-pen-to-square",
        to: "/epreuve/expression-ecrite",
      },
    ],
    features: [
      {
        icon: "pi pi-microphone",
        title: "Examinateur oral en direct",
        desc: "Vous parlez avec un examinateur IA sur les 3 tâches, avec les vrais temps, puis vous recevez une note sur 20 selon les 5 critères officiels.",
      },
      {
        icon: "pi pi-sparkles",
        title: "Correction IA qui explique",
        desc: "Votre texte annoté, la notion derrière chaque faute, une copie corrigée, une copie modèle et le palier pour viser le NCLC suivant.",
      },
      {
        icon: "pi pi-graduation-cap",
        title: "25 mini-cours de remise à niveau",
        desc: "Règle, exemples, piège, astuce et 5 exercices par fiche, reliés directement aux fautes de vos corrections.",
      },
      {
        icon: "pi pi-chart-line",
        title: "Suivi de vos points faibles",
        desc: "Les notions où vous faites le plus de fautes, classées à partir de vos vraies corrections, pour savoir quoi travailler en premier.",
      },
    ],
  },

  comparatif: {
    eyebrow: "Comparatif",
    title: "Ce qui change par rapport aux autres packs",
    columns: { us: "OCanada", them: "Les autres packs" },
    // value : true = oui, false = non, texte = précision
    rows: [
      {
        label: "Une note sur 20 après chaque correction",
        us: true,
        them: true,
      },
      {
        label: "La règle de grammaire derrière chaque faute",
        us: true,
        them: false,
      },
      {
        label: "Des mini-cours reliés à vos propres fautes",
        us: true,
        them: false,
      },
      {
        label: "Examinateur oral en direct",
        us: "Inclus",
        them: "Payant à l'unité ou en option",
      },
      { label: "Paiement Mobile Money", us: true, them: "Pas toujours" },
      {
        label: "Prix",
        us: "15 000 FCFA / mois, tout inclus",
        them: "Options en supplément",
      },
    ] as { label: string; us: boolean | string; them: boolean | string }[],
  },

  // Ajouter un témoignage à chaque client qui progresse. Format :
  // { quote: "...", name: "Patrick N.", detail: "Yaoundé, NCLC 8 en expression écrite", avatar: "/avatars/patrick.webp" }
  temoignages: {
    eyebrow: "Ils ont progressé",
    title: "Les résultats de nos candidats",
    items: [] as {
      quote: string;
      name: string;
      detail: string;
      avatar?: string;
    }[],
  },

  prix: {
    eyebrow: "Tarifs",
    title: "Commencez gratuitement, continuez pour 15 000 FCFA",
    subtitle: "Commencez avec 3 sujets offerts. Aucun prélèvement automatique.",
    gratuit: {
      name: "Gratuit",
      price: "0",
      unit: "FCFA",
      note: "Pour découvrir OCanada",
      features: [
        "3 sujets offerts",
        "Inscription avec votre numéro",
        "Aucun paiement demandé",
      ],
    },
    essentiel: {
      name: "Essentiel",
      badge: "Recommandé",
      price: "15 000",
      unit: "FCFA / mois",
      note: "Tout est inclus, sans recharge ni option payante",
      features: [
        "Les 4 épreuves en conditions réelles",
        "Examinateur oral en direct",
        "Correction IA qui nomme chaque faute",
        "Les 25 mini-cours de remise à niveau",
        "Suivi de vos points faibles",
        "Sujets alignés sur les sessions du mois",
      ],
      footnote: "Commencez par vos 3 sujets offerts",
    },
    centres: {
      name: "Centres",
      price: "Sur demande",
      note: "Pour les centres de formation et les encadreurs",
      features: [
        "Accès complet pour vos élèves",
        "Tableau de suivi : Actif, À relancer, Inactif",
        "Fiche détaillée par élève",
        "Relance WhatsApp en un clic",
      ],
      cta: "Nous contacter",
    },
  },

  ctaFinal: {
    title: "Où en êtes-vous vraiment ?",
    subtitle:
      "Créez votre compte, faites vos 3 sujets offerts et voyez ce qu'il vous reste à travailler.",
  },
};

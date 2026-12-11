import type { NavItem, NavSection } from "~/types/navigation";

// Liens principaux de la navbar
export const mainNav: NavItem[] = [
  { label: "Accueil", to: "/", icon: "pi pi-home", exact: true },
  {
    label: "Expression écrite",
    to: "/epreuve/expression-ecrite",
    icon: "pi pi-pencil",
  },
  {
    label: "Expression orale",
    to: "/epreuve/expression-orale",
    icon: "pi pi-microphone",
  },
  {
    label: "Compréhension écrite",
    to: "/epreuve/comprehension-ecrite",
    icon: "pi pi-book",
  },
  {
    label: "Compréhension orale",
    to: "/epreuve/comprehension-orale",
    icon: "pi pi-headphones",
  },
  { label: "Blog", to: "/blog", icon: "pi pi-book" },
];

// Lien vers l'espace personnel (affiché à part sur desktop)
export const accountNav: NavItem = {
  label: "Mon compte",
  to: "/mon-compte",
  icon: "pi pi-user",
};

// Liens de pied de sidebar
export const backToSiteLink: NavItem = {
  label: "Retour au site",
  to: "/",
  icon: "pi pi-arrow-left",
};
export const studentSpaceLink: NavItem = {
  label: "Espace étudiant",
  to: "/mon-compte",
  icon: "pi pi-arrow-left",
};

// Espace compte (étudiant)
export const accountSections: NavSection[] = [
  {
    title: "Épreuves",
    items: [
      {
        label: "Compréhension écrite",
        to: "/epreuve/comprehension-ecrite/series",
        icon: "pi pi-book",
      },
      {
        label: "Compréhension orale",
        to: "/epreuve/comprehension-orale/series",
        icon: "pi pi-headphones",
      },
      {
        label: "Expression écrite",
        to: "/simulateur/expression-ecrite",
        icon: "pi pi-pen-to-square",
      },
      {
        label: "Expression orale",
        to: "/simulateur-oral",
        icon: "pi pi-microphone",
      },
    ],
  },
  {
    title: "Préparation",
    items: [
      {
        label: "Tableau de bord",
        to: "/mon-compte",
        icon: "pi pi-home",
        exact: true,
      },
      {
        label: "Méthodologie",
        to: "/mon-compte/methodologie",
        icon: "pi pi-compass",
      },
      {
        label: "Remise à niveau",
        to: "/mon-compte/remise-a-niveau",
        icon: "pi pi-graduation-cap",
      },
      {
        label: "Mes tentatives",
        to: "/mon-compte/tentatives",
        icon: "pi pi-list",
      },
    ],
  },
  {
    title: "Compte",
    items: [
      { label: "Mon profil", to: "/mon-compte/profil", icon: "pi pi-user" },
      { label: "Sécurité", to: "/mon-compte/securite", icon: "pi pi-shield" },
      {
        label: "Abonnement",
        to: "/mon-compte/abonnement",
        icon: "pi pi-crown",
      },
      { label: "Factures", to: "/mon-compte/factures", icon: "pi pi-receipt" },
    ],
  },
  {
    title: "Aide",
    items: [{ label: "Support", to: "/contact", icon: "pi pi-envelope" }],
  },
];

// Espace administration
export const adminSections: NavSection[] = [
  {
    title: "Vue d'ensemble",
    items: [
      { label: "Dashboard", to: "/admin", icon: "pi pi-home", exact: true },
    ],
  },
  {
    title: "Contenu",
    items: [
      { label: "Séries", to: "/admin/series", icon: "pi pi-list" },
      { label: "Expressions", to: "/admin/expressions", icon: "pi pi-copy" },
      { label: "Plans", to: "/admin/plans", icon: "pi pi-tag" },
      { label: "Blog", to: "/admin/blog", icon: "pi pi-book" },
    ],
  },
  {
    title: "Utilisateurs",
    items: [
      { label: "Utilisateurs", to: "/admin/users", icon: "pi pi-users" },
      {
        label: "Suivi des étudiants",
        to: "/admin/suivi",
        icon: "pi pi-chart-line",
      },
      { label: "Abonnements", to: "/admin/subscriptions", icon: "pi pi-crown" },
      { label: "Paiements", to: "/admin/payments", icon: "pi pi-credit-card" },
    ],
  },

  {
    title: "Parrainage",
    items: [
      {
        label: "Ambassadeurs et ventes",
        to: "/admin/referrals",
        icon: "pi pi-star",
      },
      {
        label: "Contrats",
        to: "/admin/contrats-ambassadeurs",
        icon: "pi pi-file-edit",
      },
    ],
  },
];

// Espace ambassadeur
export const ambassadorSections: NavSection[] = [
  {
    title: "Parrainage",
    items: [
      {
        label: "Programme de parrainage",
        to: "/ambassadeur",
        icon: "pi pi-users",
        exact: true,
      },
      {
        label: "Mes étudiants",
        to: "/ambassadeur/etudiants",
        icon: "pi pi-chart-line",
      },
    ],
  },
];

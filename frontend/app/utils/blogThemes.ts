/**
 * Thèmes du blog (mêmes valeurs que le backend) et petits utilitaires d'affichage.
 */
export const BLOG_THEMES = [
  { value: "ecrit", label: "Expression écrite", icon: "pi pi-pen-to-square" },
  { value: "oral", label: "Expression orale", icon: "pi pi-microphone" },
  { value: "comprehension", label: "Compréhension", icon: "pi pi-headphones" },
  { value: "examen", label: "Examen et immigration", icon: "pi pi-flag" },
] as const;

export function blogThemeLabel(value: string | null | undefined): string {
  return BLOG_THEMES.find((t) => t.value === value)?.label ?? "";
}

export function blogThemeIcon(value: string | null | undefined): string {
  return BLOG_THEMES.find((t) => t.value === value)?.icon ?? "pi pi-book";
}

export function formatBlogDate(iso: string | null | undefined): string {
  if (!iso) return "";
  return new Date(iso).toLocaleDateString("fr-FR", { day: "numeric", month: "long", year: "numeric" });
}
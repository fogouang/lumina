/**
 * Mode d'écriture de l'expression écrite, partagé par les 3 tâches
 * et mémorisé d'une séance à l'autre.
 *   guided     : le plan, des indications et des formules
 *   autonomous : le plan seul, sans aide
 *   exam       : page blanche, comme le jour J
 */
const STORAGE_KEY = "ee-writing-mode";

export function useWritingMode() {
  const mode = useState<"guided" | "autonomous" | "exam">("ee-writing-mode", () => "guided");

  function load() {
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved === "guided" || saved === "autonomous" || saved === "exam") mode.value = saved;
    } catch {
      /* stockage indisponible : mode guidé par défaut */
    }
  }

  function save(next: "guided" | "autonomous" | "exam") {
    mode.value = next;
    try {
      localStorage.setItem(STORAGE_KEY, next);
    } catch {
      /* stockage indisponible */
    }
  }

  return { mode, load, save };
}
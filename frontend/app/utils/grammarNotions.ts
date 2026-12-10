/**
 * Notions de grammaire de la correction IA (mêmes identifiants que GRAMMAR_NOTIONS
 * dans backend/app/modules/corrections/prompts.py).
 */
export const GRAMMAR_NOTIONS: Record<string, string> = {
  passe_compose_auxiliaire: "Passé composé : choix de l'auxiliaire",
  participe_passe_forme: "Forme du participe passé",
  accord_pp_etre: "Accord du participe passé avec être",
  accord_pp_avoir: "Accord du participe passé avec avoir",
  imparfait_passe_compose: "Imparfait ou passé composé",
  conjugaison_present: "Conjugaison au présent",
  futur_conditionnel: "Futur ou conditionnel",
  subjonctif: "Subjonctif",
  accord_sujet_verbe: "Accord sujet-verbe",
  accord_adjectif: "Accord de l'adjectif",
  pronoms_cod_coi: "Pronoms COD et COI",
  pronoms_en_y: "Pronoms en et y",
  pronoms_relatifs: "Pronoms relatifs",
  prepositions: "Prépositions",
  articles: "Articles et partitifs",
  negation: "Négation",
  homophones: "Homophones (a/à, ou/où…)",
  accents: "Accents",
  ponctuation_majuscules: "Ponctuation et majuscules",
  orthographe_lexicale: "Orthographe d'un mot",
  construction_phrase: "Construction de la phrase",
  connecteurs: "Connecteurs logiques",
  registre: "Registre tu / vous",
  vocabulaire: "Choix du mot",
  repetitions: "Répétitions",
};

export function notionLabel(id: string | null | undefined): string | null {
  if (!id) return null;
  return GRAMMAR_NOTIONS[id] ?? null;
}
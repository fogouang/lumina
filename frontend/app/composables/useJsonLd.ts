// app/composables/useJsonLd.ts
// Ajoute un bloc de données structurées JSON-LD (schema.org) dans le <head>.
// La clé évite les doublons si le composant est monté plusieurs fois.

export function useJsonLd(key: string, data: Record<string, unknown>) {
  useHead({
    script: [
      {
        key: `jsonld-${key}`,
        type: "application/ld+json",
        innerHTML: JSON.stringify({ "@context": "https://schema.org", ...data }),
      },
    ],
  });
}
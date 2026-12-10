/**
 * Envoie un événement à Umami (clic, inscription, paiement…).
 * Sans effet côté serveur, en local, ou si le script est bloqué.
 */
export function useTrack() {
  function track(event: string, data?: Record<string, string | number>) {
    if (!import.meta.client) return;
    const umami = (window as unknown as { umami?: { track: (e: string, d?: object) => void } }).umami;
    umami?.track(event, data);
  }

  return { track };
}
/**
 * Réponses d'examen : sauvegarde locale + envoi groupé fiable.
 * Une réponse ne doit jamais se perdre, même si le serveur est injoignable un moment.
 */
type Answers = Record<string, string>;

/** Rejette la promesse si le serveur ne répond pas dans le délai (connexion qui "pend"). */
function withTimeout<T>(promise: Promise<T>, ms: number): Promise<T> {
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => reject(new Error("timeout")), ms);
    promise.then(
      (value) => {
        clearTimeout(timer);
        resolve(value);
      },
      (err) => {
        clearTimeout(timer);
        reject(err);
      },
    );
  });
}

export function useExamAnswers() {
  const { get, post } = useApi();

  const storageKey = (attemptId: string) => `exam-answers:${attemptId}`;

  function loadLocal(attemptId: string): Answers {
    if (import.meta.server) return {};
    try {
      return JSON.parse(localStorage.getItem(storageKey(attemptId)) || "{}");
    } catch {
      return {};
    }
  }

  function saveLocal(attemptId: string, answers: Answers) {
    if (import.meta.server) return;
    try {
      localStorage.setItem(storageKey(attemptId), JSON.stringify(answers));
    } catch {
      // stockage indisponible : l'envoi groupé reste la sécurité
    }
  }

  function clearLocal(attemptId: string) {
    if (import.meta.server) return;
    try {
      localStorage.removeItem(storageKey(attemptId));
    } catch {
      // rien à faire
    }
  }

  /** Réponses déjà connues : celles du serveur, complétées par celles de l'appareil. */
  async function restore(attemptId: string): Promise<Answers> {
    const server: Answers = {};
    try {
      const res = await withTimeout(
        get<{ data: { question_id: string; selected_answer: string }[] }>(
          `/v1/exam-attempts/${attemptId}/answers`,
        ),
        8000,
      );
      for (const a of res.data ?? []) server[a.question_id] = a.selected_answer;
    } catch {
      // serveur injoignable : on garde le local
    }
    return { ...server, ...loadLocal(attemptId) };
  }

  /** Envoie toutes les réponses des questions données, avec plusieurs essais. */
  async function syncAll(
    attemptId: string,
    answers: Answers,
    questionIds: string[],
    retries = 3,
  ) {
    const payload = questionIds
      .filter((id) => answers[id])
      .map((id) => ({ question_id: id, selected_answer: answers[id]! }));
    if (!payload.length) return;

    let lastError: unknown;
    for (let i = 0; i < retries; i++) {
      try {
        await withTimeout(
          post(`/v1/exam-attempts/${attemptId}/answers/bulk`, {
            answers: payload,
          }),
          8000,
        );
        return;
      } catch (e) {
        lastError = e;
        if (i < retries - 1) await new Promise((r) => setTimeout(r, 1000));
      }
    }
    throw lastError;
  }

  return { loadLocal, saveLocal, clearLocal, restore, syncAll };
}

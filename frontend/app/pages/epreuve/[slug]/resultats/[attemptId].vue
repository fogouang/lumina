<template>
  <div v-if="attempt" class="min-h-screen bg-canvas">
    <!-- Hero -->
    <section class="featured-panel px-4 pb-32 pt-32 sm:px-6 lg:pt-40">
      <div
        class="bg-grid animate-grid-drift pointer-events-none absolute inset-0"
        style="--app-line: rgba(255, 255, 255, 0.06)"
      />
      <div
        class="relative mx-auto flex max-w-3xl flex-col items-center text-center"
      >
        <span
          v-reveal
          class="inline-flex items-center gap-2 rounded-full border border-white/20 bg-white/10 px-3.5 py-1.5 text-xs font-semibold text-white backdrop-blur-md"
        >
          <i class="pi pi-check-circle text-green-300" />
          Série {{ attempt.series_number }} ·
          {{ fromModule ? moduleLabels[fromModule] : "Série complète" }} ·
          Terminée
        </span>

        <div
          v-reveal="{ from: 'zoom', delay: 100 }"
          class="mt-8 flex items-center gap-6 sm:gap-10"
        >
          <div class="flex flex-col items-center">
            <span
              class="text-xs font-semibold uppercase tracking-widest text-white/60"
              >Niveau</span
            >
            <span
              class="mt-1 grid size-24 place-items-center rounded-leaf bg-accent-400 font-heading text-5xl font-extrabold text-accent-950 shadow-lift"
            >
              {{ mainLevel }}
            </span>
            <span class="mt-2 text-sm font-semibold text-white/80">{{
              mainNclc
            }}</span>
          </div>
          <div class="h-24 w-px bg-white/20" />
          <div class="flex flex-col items-center">
            <span
              class="text-xs font-semibold uppercase tracking-widest text-white/60"
              >Score</span
            >
            <p
              class="mt-1 font-heading text-6xl font-extrabold leading-none text-white"
            >
              {{ mainScore }}<span class="text-2xl text-white/60">/699</span>
            </p>
          </div>
        </div>
      </div>
    </section>

    <div
      class="relative z-10 mx-auto -mt-16 max-w-5xl px-4 pb-20 sm:px-6 lg:px-8"
    >
      <!-- Statistiques -->
      <div
        v-reveal="{ delay: 200 }"
        class="grid grid-cols-2 gap-3 sm:grid-cols-4 sm:gap-4"
      >
        <div
          class="flex flex-col items-center gap-1 rounded-card border border-line bg-card p-4 text-center shadow-lift sm:p-5"
        >
          <i
            class="pi pi-check-circle text-lg text-green-600 dark:text-green-400"
          />
          <span
            class="font-heading text-2xl font-extrabold tabular-nums text-ink"
            >{{ correctCount }}</span
          >
          <span class="text-xs text-muted">Correctes</span>
        </div>
        <div
          class="flex flex-col items-center gap-1 rounded-card border border-line bg-card p-4 text-center shadow-lift sm:p-5"
        >
          <i
            class="pi pi-times-circle text-lg text-red-600 dark:text-red-400"
          />
          <span
            class="font-heading text-2xl font-extrabold tabular-nums text-ink"
            >{{ incorrectCount }}</span
          >
          <span class="text-xs text-muted">Incorrectes</span>
        </div>
        <div
          class="flex flex-col items-center gap-1 rounded-card border border-line bg-card p-4 text-center shadow-lift sm:p-5"
        >
          <i class="pi pi-minus-circle text-lg text-faint" />
          <span
            class="font-heading text-2xl font-extrabold tabular-nums text-ink"
            >{{ unansweredCount }}</span
          >
          <span class="text-xs text-muted">Non traitées</span>
        </div>
        <div
          class="flex flex-col items-center gap-1 rounded-card border border-line bg-card p-4 text-center shadow-lift sm:p-5"
        >
          <i class="pi pi-clock text-lg text-accent-600" />
          <span
            class="font-heading text-2xl font-extrabold tabular-nums text-ink"
            >{{ timeSpent }}</span
          >
          <span class="text-xs text-muted">Temps passé</span>
        </div>
      </div>

      <!-- Conseil questions sans réponse -->
      <div
        v-if="unansweredCount > 0"
        v-reveal="{ delay: 220 }"
        class="mt-4 flex items-start gap-3 rounded-2xl border border-accent-200 bg-accent-50 p-4 dark:border-accent-900 dark:bg-accent-950"
      >
        <i
          class="pi pi-info-circle mt-0.5 shrink-0 text-accent-700 dark:text-accent-300"
        />
        <p class="text-sm leading-relaxed text-accent-900 dark:text-accent-200">
          <strong class="font-bold"
            >{{ unansweredCount }} question{{
              unansweredCount > 1 ? "s" : ""
            }}
            non traitée{{ unansweredCount > 1 ? "s" : "" }}</strong
          >
          sur {{ totalCount }} : l'épreuve s'est arrêtée avant la fin. Chaque
          question non traitée vaut 0 point. Entraînez-vous à garder un rythme
          régulier pour atteindre la dernière question dans le temps imparti.
        </p>
      </div>

      <!-- Aperçu -->
      <div
        v-reveal="{ delay: 250 }"
        class="mt-6 rounded-card border border-line bg-card p-6 shadow-soft"
      >
        <h2
          class="mb-5 border-b border-line pb-3.5 font-heading text-base font-bold text-ink"
        >
          Aperçu des réponses
        </h2>
        <div class="grid grid-cols-8 gap-1.5 sm:grid-cols-10 md:grid-cols-13">
          <button
            v-for="(question, idx) in questionsFiltered"
            :key="question.id"
            type="button"
            :title="`Question ${question.question_number} : ${STATUS_UI[statusOf(question)].label}`"
            class="grid aspect-square place-items-center rounded-lg text-xs font-bold transition-transform duration-200 hover:scale-110"
            :class="STATUS_UI[statusOf(question)].dot"
            @click="scrollToQuestion(idx)"
          >
            {{ numberInModule[question.id] }}
          </button>
        </div>
        <div
          class="mt-4 flex flex-wrap gap-4 border-t border-line pt-3 text-xs text-muted"
        >
          <span class="inline-flex items-center gap-1.5">
            <span class="size-3 rounded bg-green-400" />
            Correcte
          </span>
          <span class="inline-flex items-center gap-1.5">
            <span class="size-3 rounded bg-red-400" />
            Incorrecte
          </span>
          <span class="inline-flex items-center gap-1.5">
            <span class="size-3 rounded bg-card-2 ring-1 ring-line" />
            Non traitée
          </span>
        </div>
      </div>

      <!-- Actions -->
      <div class="mt-6 flex flex-col justify-center gap-3 sm:flex-row">
        <AppCta
          :to="backLink"
          :label="fromSeriesId ? 'Autres modules' : 'Retour aux séries'"
          icon="pi pi-arrow-left"
          icon-pos="left"
          variant="outline"
          size="md"
        />
        <AppCta
          :to="`/epreuve/${slug}/series/${attempt.series_id}`"
          :label="fromSeriesId ? 'Refaire ce module' : 'Refaire cette série'"
          icon="pi pi-refresh"
          icon-pos="left"
          size="md"
        />
      </div>

      <!-- Correction détaillée -->
      <div class="mt-12">
        <h2
          class="mb-5 font-heading text-2xl font-extrabold tracking-tight text-ink"
        >
          Correction détaillée
        </h2>

        <div class="flex flex-col gap-5">
          <article
            v-for="(question, idx) in questionsFiltered"
            :id="`question-${idx}`"
            :key="question.id"
            class="scroll-mt-28 overflow-hidden rounded-card border bg-card shadow-soft"
            :class="STATUS_UI[statusOf(question)].card"
          >
            <!-- En-tête -->
            <div
              class="flex flex-wrap items-center justify-between gap-3 border-b px-5 py-3.5"
              :class="STATUS_UI[statusOf(question)].header"
            >
              <div class="flex items-center gap-3">
                <span
                  class="grid size-8 place-items-center rounded-full text-white"
                  :class="STATUS_UI[statusOf(question)].icon"
                >
                  <i
                    :class="[STATUS_UI[statusOf(question)].iconName, 'text-xs']"
                  />
                </span>
                <div>
                  <p class="font-heading text-sm font-bold text-ink">
                    Question {{ numberInModule[question.id] }}
                  </p>
                  <p class="text-xs text-muted">
                    {{
                      question.type === "oral"
                        ? "Compréhension orale"
                        : "Compréhension écrite"
                    }}
                  </p>
                </div>
              </div>
              <span
                class="rounded-full px-3 py-1 text-xs font-bold"
                :class="STATUS_UI[statusOf(question)].badge"
              >
                {{
                  statusOf(question) === "correct"
                    ? `Correct +${answersMap[question.id]?.points_earned} pts`
                    : STATUS_UI[statusOf(question)].label
                }}
              </span>
            </div>

            <div class="flex flex-col gap-4 p-5">
              <!-- Audio (oral) -->
              <ExamAudioPlayer
                v-if="question.type === 'oral' && question.audio_url"
                :src="mediaUrl(question.audio_url) ?? ''"
              />

              <!-- Image (oral et écrit) -->
              <img
                v-if="question.image_url"
                :src="mediaUrl(question.image_url) ?? ''"
                class="mx-auto max-h-96 w-auto rounded-2xl border border-line object-contain"
                alt="Document"
              />

              <!-- Texte (écrit, sans image) -->
              <div
                v-else-if="
                  question.type === 'written' && question.question_text
                "
                class="whitespace-pre-wrap rounded-2xl border-l-4 border-primary bg-canvas p-5 text-[0.9375rem] leading-relaxed text-ink"
              >
                {{ question.question_text }}
              </div>

              <!-- Question posée -->
              <p
                v-if="question.asked_question"
                class="font-heading text-lg font-bold leading-snug text-ink"
              >
                {{ question.asked_question }}
              </p>

              <!-- Réponses -->
              <div class="flex flex-col gap-2">
                <div
                  v-for="opt in getOptions(question)"
                  :key="opt.key"
                  class="flex items-start gap-3 rounded-2xl border-2 p-3.5"
                  :class="
                    isSelectedCorrect(opt.key, answersMap[question.id])
                      ? 'border-green-400 bg-green-50 dark:border-green-700 dark:bg-green-950'
                      : isSelectedWrong(opt.key, answersMap[question.id])
                        ? 'border-red-400 bg-red-50 dark:border-red-700 dark:bg-red-950'
                        : isCorrectAnswer(opt.key, question)
                          ? 'border-dashed border-green-400 bg-green-50/50 dark:border-green-700 dark:bg-green-950/40'
                          : 'border-line bg-card'
                  "
                >
                  <span
                    class="grid size-7 shrink-0 place-items-center rounded-[0.7rem_0.2rem] font-heading text-xs font-extrabold"
                    :class="
                      isSelectedCorrect(opt.key, answersMap[question.id]) ||
                      isCorrectAnswer(opt.key, question)
                        ? 'bg-green-500 text-white'
                        : isSelectedWrong(opt.key, answersMap[question.id])
                          ? 'bg-red-500 text-white'
                          : 'bg-card-2 text-muted'
                    "
                  >
                    {{ opt.key.toUpperCase() }}
                  </span>
                  <span
                    class="flex-1 pt-0.5 text-sm leading-relaxed text-ink"
                    >{{ opt.text }}</span
                  >
                  <span
                    v-if="isSelectedCorrect(opt.key, answersMap[question.id])"
                    class="shrink-0 text-xs font-bold text-green-700 dark:text-green-400"
                  >
                    Votre réponse
                    <i class="pi pi-check ml-0.5 text-[0.65rem]" />
                  </span>
                  <span
                    v-else-if="
                      isSelectedWrong(opt.key, answersMap[question.id])
                    "
                    class="shrink-0 text-xs font-bold text-red-700 dark:text-red-400"
                  >
                    Votre réponse
                    <i class="pi pi-times ml-0.5 text-[0.65rem]" />
                  </span>
                  <span
                    v-else-if="isCorrectAnswer(opt.key, question)"
                    class="shrink-0 text-xs font-bold text-green-700 dark:text-green-400"
                  >
                    Bonne réponse
                  </span>
                </div>
              </div>

              <!-- Explication -->
              <div
                v-if="question.explanation"
                class="flex items-start gap-3 rounded-2xl border-l-4 border-accent-400 bg-accent-50 p-4 dark:bg-accent-950"
              >
                <i
                  class="pi pi-lightbulb mt-0.5 shrink-0 text-accent-700 dark:text-accent-300"
                />
                <p
                  class="text-sm leading-relaxed text-accent-900 dark:text-accent-200"
                >
                  {{ question.explanation }}
                </p>
              </div>
            </div>
          </article>
        </div>
      </div>
    </div>
  </div>

  <!-- Chargement -->
  <div
    v-else-if="loading"
    class="flex min-h-screen flex-col items-center justify-center gap-3 bg-canvas"
  >
    <i class="pi pi-spin pi-spinner text-3xl text-primary" />
    <p class="text-sm text-muted">Chargement des résultats...</p>
  </div>

  <!-- Erreur -->
  <div
    v-else
    class="flex min-h-screen items-center justify-center bg-canvas p-4"
  >
    <div
      class="flex max-w-md flex-col items-center gap-4 rounded-card border border-line bg-card p-8 text-center shadow-lift"
    >
      <span
        class="grid size-14 place-items-center rounded-full bg-red-100 text-red-600 dark:bg-red-950 dark:text-red-400"
      >
        <i class="pi pi-exclamation-triangle text-xl" />
      </span>
      <p class="text-muted">{{ error }}</p>
      <AppCta
        :to="`/epreuve/${slug}/series`"
        label="Retour aux séries"
        icon="pi pi-arrow-left"
        icon-pos="left"
        variant="outline"
        size="md"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import type { ExamAttemptDetailResponse } from "#shared/api/models/ExamAttemptDetailResponse";
import type { SuccessResponse_ExamAttemptDetailResponse_ } from "#shared/api/models/SuccessResponse_ExamAttemptDetailResponse_";
import type { SuccessResponse_list_dict__ } from "#shared/api/models/SuccessResponse_list_dict__";
import type { QuestionResponse } from "#shared/api/models/QuestionResponse";
import type { SuccessResponse_list_QuestionResponse__ } from "#shared/api/models/SuccessResponse_list_QuestionResponse__";
import { site } from "~/config/site";

definePageMeta({ middleware: "auth", layout: "exam" });

const route = useRoute();
const { get } = useApi();
const { mediaUrl } = useMedia();
const slug = route.params.slug as string;
const attemptId = route.params.attemptId as string;

const loading = ref(true);
const error = ref<string | null>(null);
const attempt = ref<ExamAttemptDetailResponse | null>(null);
const answers = ref<Record<string, any>[]>([]);
const questions = ref<QuestionResponse[]>([]);

// Map réponses par question_id pour accès O(1)
const answersMap = computed(() => {
  const map: Record<string, any> = {};
  for (const ans of answers.value) {
    map[ans.question_id] = ans;
  }
  return map;
});

const fromSeriesId = route.query.from as string | undefined;
const fromModule = route.query.module as string | undefined; // 'co' | 'ce' | 'ee' | 'eo' | undefined

const backLink = computed(() =>
  fromSeriesId
    ? `/epreuve/${slug}/series/${fromSeriesId}`
    : `/epreuve/${slug}/series`,
);

const moduleLabels: Record<string, string> = {
  co: "Compréhension Orale",
  ce: "Compréhension Écrite",
  ee: "Expression Écrite",
  eo: "Expression Orale",
};

// Questions affichées : toutes celles du module (répondues ou non)
const questionsFiltered = computed(() => {
  if (!fromModule) return questions.value;
  if (fromModule === "co")
    return questions.value.filter((q) => q.type === "oral");
  if (fromModule === "ce")
    return questions.value.filter((q) => q.type === "written");
  return []; // ee et eo n'ont pas de questions QCM
});

// Numéro affiché : position dans son module (1 à 39), pas le numéro brut en base (40 à 78 pour l'écrit)
const numberInModule = computed(() => {
  const map: Record<string, number> = {};
  const counters: Record<string, number> = {};
  for (const q of questions.value) {
    counters[q.type] = (counters[q.type] ?? 0) + 1;
    map[q.id] = counters[q.type]!;
  }
  return map;
});

onMounted(async () => {
  try {
    const [attemptRes, answersRes] = await Promise.all([
      get<SuccessResponse_ExamAttemptDetailResponse_>(
        `/v1/exam-attempts/${attemptId}`,
      ),
      get<SuccessResponse_list_dict__>(
        `/v1/exam-attempts/${attemptId}/answers`,
      ),
    ]);
    attempt.value = attemptRes.data ?? null;
    answers.value = (answersRes.data as unknown as any[]) ?? [];

    if (attempt.value?.series_id) {
      const questionsRes = await get<SuccessResponse_list_QuestionResponse__>(
        `/v1/series/${attempt.value.series_id}/questions`,
      );
      questions.value = (questionsRes.data ?? []).sort(
        (a, b) => a.question_number - b.question_number,
      );
    }
  } catch {
    error.value = "Impossible de charger les résultats.";
  } finally {
    loading.value = false;
  }
});

// ── Statut d'une question ─────────────────────────────────────
type QStatus = "correct" | "wrong" | "skipped";

function statusOf(q: QuestionResponse): QStatus {
  const ans = answersMap.value[q.id];
  if (!ans || !ans.selected_answer) return "skipped";
  return ans.is_correct ? "correct" : "wrong";
}

const STATUS_UI: Record<
  QStatus,
  {
    label: string;
    dot: string;
    card: string;
    header: string;
    icon: string;
    iconName: string;
    badge: string;
  }
> = {
  correct: {
    label: "Correcte",
    dot: "bg-green-100 text-green-700 dark:bg-green-950 dark:text-green-300",
    card: "border-green-200 dark:border-green-900",
    header:
      "border-green-200 bg-green-50 dark:border-green-900 dark:bg-green-950",
    icon: "bg-green-500",
    iconName: "pi pi-check",
    badge: "bg-green-500 text-white",
  },
  wrong: {
    label: "Incorrect",
    dot: "bg-red-100 text-red-700 dark:bg-red-950 dark:text-red-300",
    card: "border-red-200 dark:border-red-900",
    header: "border-red-200 bg-red-50 dark:border-red-900 dark:bg-red-950",
    icon: "bg-red-500",
    iconName: "pi pi-times",
    badge: "bg-red-100 text-red-700 dark:bg-red-900 dark:text-red-200",
  },
  skipped: {
    label: "Non traitée",
    dot: "bg-card-2 text-faint ring-1 ring-line",
    card: "border-line",
    header: "border-line bg-card-2",
    icon: "bg-faint",
    iconName: "pi pi-minus",
    badge: "bg-card-2 text-muted ring-1 ring-line",
  },
};

// ── Compteurs ─────────────────────────────────────────────────
const totalCount = computed(() => questionsFiltered.value.length);
const correctCount = computed(
  () => questionsFiltered.value.filter((q) => statusOf(q) === "correct").length,
);
const incorrectCount = computed(
  () => questionsFiltered.value.filter((q) => statusOf(q) === "wrong").length,
);
const unansweredCount = computed(
  () => questionsFiltered.value.filter((q) => statusOf(q) === "skipped").length,
);

// ── Score, niveau, NCLC ──────────────────────────────────────
// Type de compréhension affiché : module choisi, sinon l'oral s'il existe
const mainType = computed<"oral" | "written">(() => {
  if (fromModule === "ce") return "written";
  if (fromModule === "co") return "oral";
  return attempt.value?.oral_score != null ? "oral" : "written";
});

const mainScore = computed(() =>
  mainType.value === "oral"
    ? (attempt.value?.oral_score ?? 0)
    : (attempt.value?.written_score ?? 0),
);

const mainLevel = computed(
  () =>
    (mainType.value === "oral"
      ? attempt.value?.oral_level
      : attempt.value?.written_level) ?? "-",
);

// Barème IRCC TCF Canada (tests passés après le 10 décembre 2023) : score minimum par NCLC
const NCLC_THRESHOLDS: Record<"oral" | "written", [number, number][]> = {
  oral: [
    [549, 10],
    [523, 9],
    [503, 8],
    [458, 7],
    [398, 6],
    [369, 5],
    [331, 4],
  ],
  written: [
    [549, 10],
    [524, 9],
    [499, 8],
    [453, 7],
    [406, 6],
    [375, 5],
    [342, 4],
  ],
};

const mainNclc = computed(() => {
  const score = mainScore.value;
  const found = NCLC_THRESHOLDS[mainType.value].find(([min]) => score >= min);
  if (!found) return "NCLC inférieur à 4";
  return found[1] === 10 ? "NCLC 10 et plus" : `NCLC ${found[1]}`;
});

// ── Temps passé (mm:ss) ───────────────────────────────────────
const elapsedSeconds = route.query.elapsed
  ? parseInt(route.query.elapsed as string)
  : null;

function formatDuration(totalSeconds: number): string {
  const h = Math.floor(totalSeconds / 3600);
  const m = Math.floor((totalSeconds % 3600) / 60);
  const s = totalSeconds % 60;
  const mm = String(m).padStart(2, "0");
  const ss = String(s).padStart(2, "0");
  return h > 0 ? `${h}:${mm}:${ss}` : `${m}:${ss}`;
}

const timeSpent = computed(() => {
  if (elapsedSeconds !== null) return formatDuration(elapsedSeconds);
  if (!attempt.value?.started_at || !attempt.value?.completed_at) return "-";
  const start = new Date(attempt.value.started_at).getTime();
  const end = new Date(attempt.value.completed_at).getTime();
  return formatDuration(Math.round((end - start) / 1000));
});

// ── Options ───────────────────────────────────────────────────
function getOptions(q: QuestionResponse) {
  return [
    { key: "A", text: q.option_a },
    { key: "B", text: q.option_b },
    { key: "C", text: q.option_c },
    { key: "D", text: q.option_d },
  ];
}

function isSelectedCorrect(key: string, ans: any): boolean {
  return ans?.selected_answer?.toUpperCase() === key && ans?.is_correct;
}

function isSelectedWrong(key: string, ans: any): boolean {
  return ans?.selected_answer?.toUpperCase() === key && !ans?.is_correct;
}

function isCorrectAnswer(key: string, q: QuestionResponse): boolean {
  return q.correct_answer?.toUpperCase() === key;
}

// ── Scroll vers question ──────────────────────────────────────
function scrollToQuestion(idx: number) {
  const el = document.getElementById(`question-${idx}`);
  el?.scrollIntoView({ behavior: "smooth", block: "center" });
}

useHead({ title: `Résultats | ${site.name}` });
</script>

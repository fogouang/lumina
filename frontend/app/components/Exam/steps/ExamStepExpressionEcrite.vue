<template>
  <div class="min-h-screen bg-canvas">
    <!-- Barre du haut (comme le simulateur) -->
    <header
      class="sticky top-0 z-40 border-b border-line bg-card/90 backdrop-blur-md"
    >
      <div class="flex h-14 items-center justify-between gap-3 px-4 sm:px-5">
        <div class="flex min-w-0 items-center gap-3">
          <button
            type="button"
            aria-label="Quitter le module"
            class="grid size-9 shrink-0 place-items-center rounded-xl text-muted transition-colors hover:bg-card-2 hover:text-primary"
            @click="emit('quit')"
          >
            <i class="pi pi-arrow-left text-sm" />
          </button>
          <div class="min-w-0">
            <p class="truncate text-sm font-bold leading-tight text-ink">
              Expression écrite
            </p>
            <p class="truncate text-xs text-muted">3 tâches · 60 minutes</p>
          </div>
        </div>

        <div v-if="!correction" class="flex flex-1 justify-center">
          <div
            class="flex items-center gap-1.5 rounded-full border px-3 py-1 font-mono text-sm font-bold tabular-nums"
            :class="{
              'border-emerald-200 bg-emerald-50 text-emerald-700 dark:border-emerald-500/30 dark:bg-emerald-500/10 dark:text-emerald-300':
                timeLeft > 20 * 60,
              'border-amber-200 bg-amber-50 text-amber-700 dark:border-amber-500/30 dark:bg-amber-500/10 dark:text-amber-300':
                timeLeft <= 20 * 60 && timeLeft > 10 * 60,
              'animate-pulse border-red-200 bg-red-50 text-red-700 dark:border-red-500/30 dark:bg-red-500/10 dark:text-red-300':
                timeLeft <= 10 * 60,
            }"
          >
            <i class="pi pi-clock" />
            {{ formattedTime }}
          </div>
        </div>
        <div v-else class="flex-1" />

        <button
          type="button"
          class="inline-flex shrink-0 items-center gap-1.5 rounded-full px-3 py-1 text-sm font-bold transition-colors"
          :class="
            aiCredits > 0
              ? 'bg-accent-100 text-accent-800 hover:bg-accent-200 dark:bg-accent-500/15 dark:text-accent-300'
              : 'bg-red-100 text-red-700 hover:bg-red-200 dark:bg-red-500/15 dark:text-red-300'
          "
          aria-label="Acheter des crédits IA"
          @click="openBuyCredits()"
        >
          <i class="pi pi-bolt text-xs" />
          {{ aiCredits }} crédit{{ aiCredits > 1 ? "s" : "" }}
        </button>
      </div>
    </header>

    <div class="flex min-h-[calc(100vh-3.5rem)]">
      <!-- Navigation (gauche) -->
      <aside
        v-if="!correction"
        class="sticky top-14 hidden h-[calc(100vh-3.5rem)] w-60 shrink-0 flex-col overflow-y-auto border-r border-line bg-card lg:flex"
      >
        <p
          class="px-4 pb-2 pt-4 text-[0.65rem] font-bold uppercase tracking-widest text-faint"
        >
          Navigation
        </p>
        <div class="flex flex-col gap-1 px-2">
          <button
            v-for="(t, i) in tasksMeta"
            :key="t.key"
            type="button"
            class="flex items-center gap-2.5 rounded-xl border px-3 py-2.5 text-left transition-all"
            :class="
              activeTask === i
                ? 'border-primary/30 bg-primary/5'
                : 'border-transparent hover:bg-card-2'
            "
            @click="activeTask = i"
          >
            <span
              class="grid size-8 shrink-0 place-items-center rounded-full text-xs font-bold text-white"
              :class="
                isTaskDone(i)
                  ? 'bg-linear-to-b from-emerald-400 to-emerald-600 shadow-[inset_0_-2px_0_rgb(0_0_0/0.2)]'
                  : 'brand-gradient shadow-[inset_0_-2px_0_rgb(0_0_0/0.2)]'
              "
            >
              <i v-if="isTaskDone(i)" class="pi pi-check text-[0.65rem]" />
              <span v-else>{{ i + 1 }}</span>
            </span>
            <div class="min-w-0">
              <p class="truncate text-xs font-semibold text-ink">
                {{ t.shortLabel }}
              </p>
              <p class="font-mono text-[0.65rem] tabular-nums text-faint">
                {{ wc(answers[t.key]) }}/{{ t.max }}
              </p>
            </div>
          </button>
        </div>

        <div
          v-if="!correction"
          class="mt-auto flex flex-col gap-2 border-t border-line p-3"
        >
          <AppButton
            v-if="aiCredits > 0"
            label="Soumettre"
            icon="pi pi-bolt"
            icon-pos="right"
            variant="gradient"
            block
            :loading="submitting"
            :disabled="!allAnswered"
            @click="submitAll"
          />
          <AppButton
            label="Télécharger PDF"
            icon="pi pi-download"
            icon-pos="right"
            variant="secondary"
            block
            :loading="generatingPdf"
            :disabled="!allAnswered"
            @click="downloadPdf"
          />
          <p class="text-center text-[0.65rem] leading-snug text-faint">
            <span v-if="!allAnswered">Complétez les 3 tâches</span>
            <span v-else-if="aiCredits > 0"
              >Prêt · <strong class="text-ink">1 crédit IA</strong></span
            >
            <span v-else>Pas de crédit : téléchargez votre devoir</span>
          </p>
        </div>
      </aside>

      <!-- Zone centrale -->
      <main
        class="flex min-w-0 flex-1 flex-col gap-4 px-4 py-5 lg:px-6"
        :class="correction ? 'mx-auto w-full max-w-6xl' : ''"
      >
        <!-- Pas de crédits -->
        <div
          v-if="aiCredits === 0 && !correction"
          class="flex flex-col gap-3 rounded-2xl border border-accent-200 bg-accent-50 p-4 sm:flex-row sm:items-center dark:border-accent-500/25 dark:bg-accent-500/10"
        >
          <i
            class="pi pi-exclamation-triangle shrink-0 text-accent-700 dark:text-accent-300"
          />
          <div class="flex-1 text-sm">
            <p class="font-bold text-ink">Pas de crédit IA</p>
            <p class="text-muted">
              Vous pouvez rédiger et télécharger votre devoir en PDF. Pour
              obtenir votre note et la correction, il faut au moins 1 crédit.
            </p>
          </div>
          <AppButton
            label="Acheter des crédits"
            icon="pi pi-plus"
            variant="accent"
            size="small"
            class="shrink-0"
            @click="openBuyCredits()"
          />
        </div>

        <!-- ── RÉDACTION ── -->
        <template v-if="!correction">
          <section
            class="overflow-hidden rounded-card border border-line bg-card shadow-soft"
          >
            <div
              class="flex items-center gap-3 border-b border-line bg-card-2/50 px-5 py-3.5"
            >
              <span
                class="grid size-9 shrink-0 place-items-center rounded-leaf brand-gradient text-sm font-bold text-white shadow-brand"
              >
                {{ activeTask + 1 }}
              </span>
              <div class="min-w-0 flex-1">
                <p class="text-sm font-bold text-ink">
                  {{ currentMeta.label }}
                </p>
                <p class="text-xs text-muted">
                  {{ currentMeta.min }}–{{ currentMeta.max }} mots recommandés
                </p>
              </div>
              <span
                class="shrink-0 rounded-full bg-accent-100 px-2.5 py-1 text-xs font-bold text-accent-800 dark:bg-accent-500/15 dark:text-accent-300"
              >
                {{ currentMeta.typeLabel }}
              </span>
            </div>

            <!-- Consigne -->
            <div class="border-b border-line px-5 py-4">
              <p
                v-if="activeTask === 0"
                class="text-sm leading-relaxed text-ink"
              >
                {{ tasks[0]?.instruction_text }}
              </p>
              <p
                v-else-if="activeTask === 1"
                class="text-sm leading-relaxed text-ink"
              >
                {{ tasks[1]?.instruction_text }}
              </p>
              <template v-else>
                <h3 class="mb-3 font-heading text-base font-bold text-ink">
                  {{ tasks[2]?.title }}
                </h3>
                <div class="grid grid-cols-1 gap-3 md:grid-cols-2">
                  <div
                    v-if="tasks[2]?.document_1"
                    class="rounded-2xl border border-accent-200 bg-accent-50 p-3.5 dark:border-accent-500/25 dark:bg-accent-500/10"
                  >
                    <p
                      class="mb-1.5 text-[0.65rem] font-bold uppercase tracking-wider text-accent-800 dark:text-accent-300"
                    >
                      Document 1
                    </p>
                    <p class="text-sm leading-relaxed text-ink">
                      {{ tasks[2].document_1 }}
                    </p>
                  </div>
                  <div
                    v-if="tasks[2]?.document_2"
                    class="rounded-2xl border border-primary/20 bg-primary/5 p-3.5"
                  >
                    <p
                      class="mb-1.5 text-[0.65rem] font-bold uppercase tracking-wider text-primary"
                    >
                      Document 2
                    </p>
                    <p class="text-sm leading-relaxed text-ink">
                      {{ tasks[2].document_2 }}
                    </p>
                  </div>
                </div>
              </template>
            </div>

            <!-- Tâche 1 : rédaction guidée -->
            <EeTask1Writer
              v-show="activeTask === 0"
              ref="task1Writer"
              v-model="answers.task1"
              :instruction="tasks[0]?.instruction_text ?? ''"
              :word-min="tasks[0]?.word_count_min ?? 60"
              :word-max="tasks[0]?.word_count_max ?? 120"
            />

            <!-- Tâche 2 : rédaction guidée -->
            <EeTask2Writer
              v-show="activeTask === 1"
              ref="task2Writer"
              v-model="answers.task2"
              :instruction="tasks[1]?.instruction_text ?? ''"
              :word-min="tasks[1]?.word_count_min ?? 120"
              :word-max="tasks[1]?.word_count_max ?? 150"
            />

            <!-- Tâche 3 : rédaction guidée -->
            <EeTask3Writer
              v-show="activeTask === 2"
              ref="task3Writer"
              v-model="answers.task3"
              :documents="
                [tasks[2]?.document_1, tasks[2]?.document_2].filter(
                  (d): d is string => !!d,
                )
              "
              :word-min="tasks[2]?.word_count_min ?? 120"
              :word-max="tasks[2]?.word_count_max ?? 180"
            />
          </section>

          <!-- Navigation mobile -->
          <div class="flex items-center justify-between gap-3 lg:hidden">
            <AppButton
              label="Précédent"
              icon="pi pi-chevron-left"
              variant="secondary"
              :disabled="activeTask === 0"
              @click="activeTask--"
            />
            <span class="font-heading text-sm font-bold tabular-nums text-muted"
              >Tâche {{ activeTask + 1 }} / 3</span
            >
            <AppButton
              v-if="activeTask < 2"
              label="Suivant"
              icon="pi pi-chevron-right"
              icon-pos="right"
              variant="secondary"
              @click="activeTask++"
            />
            <AppButton
              v-else-if="aiCredits > 0"
              label="Soumettre"
              icon="pi pi-bolt"
              icon-pos="right"
              variant="gradient"
              :loading="submitting"
              :disabled="!allAnswered"
              @click="submitAll"
            />
            <AppButton
              v-else
              label="PDF"
              icon="pi pi-download"
              icon-pos="right"
              variant="secondary"
              :loading="generatingPdf"
              :disabled="!allAnswered"
              @click="downloadPdf"
            />
          </div>
        </template>

        <!-- ── RÉSULTATS ── -->
        <template v-else>
          <EeCorrectionResult
            :correction="correction"
            :texts="[answers.task1, answers.task2, answers.task3]"
            :subjects="[
              tasks[0]?.instruction_text ?? '',
              tasks[1]?.instruction_text ?? '',
              tasks[2]?.title ?? '',
            ]"
            :documents="
              [tasks[2]?.document_1, tasks[2]?.document_2].filter(
                (d): d is string => !!d,
              )
            "
          >
            <template #actions>
              <div class="flex justify-center pb-8">
                <AppButton
                  label="Continuer"
                  icon="pi pi-arrow-right"
                  icon-pos="right"
                  variant="gradient"
                  size="large"
                  @click="emit('next-step')"
                />
              </div>
            </template>
          </EeCorrectionResult>
        </template>
      </main>

      <!-- Outils (droite) -->
      <aside
        class="sticky top-14 hidden h-[calc(100vh-3.5rem)] w-56 shrink-0 flex-col gap-5 overflow-y-auto border-l border-line bg-card p-4 xl:flex"
      >
        <p
          class="text-[0.65rem] font-bold uppercase tracking-widest text-faint"
        >
          Outils
        </p>

        <div class="flex flex-col gap-2">
          <p class="text-xs font-semibold text-muted">Caractères spéciaux</p>
          <div class="flex flex-wrap gap-1.5">
            <button
              v-for="ch in specialChars"
              :key="ch"
              type="button"
              :aria-label="`Insérer ${ch}`"
              class="grid size-8 place-items-center rounded-lg border border-line bg-card-2 text-sm font-medium text-ink shadow-[inset_0_-2px_0_rgb(15_23_42/0.06)] transition-all hover:-translate-y-px hover:border-primary/40 hover:text-primary active:translate-y-px"
              @click="insertChar(ch)"
            >
              {{ ch }}
            </button>
          </div>
        </div>

        <div class="flex flex-col gap-3">
          <p class="text-xs font-semibold text-muted">Progression</p>
          <div
            v-for="(t, i) in tasksMeta"
            :key="t.key"
            class="flex flex-col gap-1"
          >
            <div class="flex items-center justify-between">
              <span class="text-xs text-muted">Tâche {{ i + 1 }}</span>
              <span
                class="font-mono text-[0.65rem] font-semibold tabular-nums"
                :class="wcClass(wc(answers[t.key]), t.min, t.max)"
              >
                {{ wc(answers[t.key]) }}/{{ t.max }}
              </span>
            </div>
            <div class="h-1.5 overflow-hidden rounded-full bg-line">
              <div
                class="h-full rounded-full transition-all duration-300"
                :class="{
                  'bg-red-400': wc(answers[t.key]) < t.min,
                  'bg-emerald-500':
                    wc(answers[t.key]) >= t.min && wc(answers[t.key]) <= t.max,
                  'bg-amber-400': wc(answers[t.key]) > t.max,
                }"
                :style="{
                  width:
                    Math.min(100, (wc(answers[t.key]) / t.max) * 100) + '%',
                }"
              />
            </div>
          </div>
        </div>

        <div
          class="mt-auto flex gap-2 rounded-2xl border border-accent-200 bg-accent-50 p-3 dark:border-accent-500/25 dark:bg-accent-500/10"
        >
          <i
            class="pi pi-info-circle mt-0.5 shrink-0 text-xs text-accent-700 dark:text-accent-300"
          />
          <p class="text-[0.65rem] leading-snug text-ink">
            Laisser une tâche vide entraîne automatiquement une note
            éliminatoire de 0/20.
          </p>
        </div>
      </aside>
    </div>

    <BuyCreditsDialog />
  </div>
</template>

<script setup lang="ts">
import type { ExpressionTaskResponse } from "#shared/api/models/ExpressionTaskResponse";
import type { AICorrectionResponse } from "#shared/api/models/AICorrectionResponse";
import type { EECombinedCorrectionResponse } from "#shared/api/models/EECombinedCorrectionResponse";

const props = defineProps<{
  tasks: ExpressionTaskResponse[]; // les 3 tâches written
  attemptId: string;
  aiCredits: number;
}>();

const emit = defineEmits<{ "next-step": []; quit: [] }>();

const { post, get } = useApi();
const toast = useToast();
const { open: openBuyCredits } = useBuyCreditsDialog();

const activeTask = ref(0);
const task1Writer = useTemplateRef("task1Writer");
const task2Writer = useTemplateRef("task2Writer");
const task3Writer = useTemplateRef("task3Writer");
const submitting = ref(false);
const generatingPdf = ref(false);

// Identifiants des 3 expressions enregistrées : un nouvel essai ne les renvoie pas
const savedIds = ref<string[]>([]);

const specialChars = [
  "é",
  "è",
  "ê",
  "ë",
  "à",
  "â",
  "ù",
  "û",
  "ü",
  "ç",
  "ô",
  "œ",
  "æ",
  "ï",
  "·",
  "»",
  "«",
];

const answers = reactive({ task1: "", task2: "", task3: "" });

const correction = ref<EECombinedCorrectionResponse | null>(null);

type TaskMeta = {
  key: "task1" | "task2" | "task3";
  label: string;
  shortLabel: string;
  typeLabel: string;
  min: number;
  max: number;
};

const tasksMeta = computed<TaskMeta[]>(() =>
  props.tasks.slice(0, 3).map((t, i) => ({
    key: `task${i + 1}` as "task1" | "task2" | "task3",
    label: `Tâche ${i + 1} - ${(["Message", "Narration", "Argumentation"] as const)[i] ?? "Tâche"}`,
    shortLabel:
      (["Message", "Narration", "Argumentation"] as const)[i] ?? "Tâche",
    typeLabel:
      (["Message court", "Narration / Blog", "Argumentation"] as const)[i] ??
      "Tâche",
    min: t.word_count_min ?? 0,
    max: t.word_count_max ?? 999,
  })),
);

const currentMeta = computed<TaskMeta>(
  () =>
    tasksMeta.value[activeTask.value] ?? {
      key: "task1",
      label: "Tâche 1 - Message",
      shortLabel: "Message",
      typeLabel: "Message court",
      min: 0,
      max: 999,
    },
);

const allAnswered = computed(() =>
  tasksMeta.value.every((t) => wc(answers[t.key]) >= t.min),
);

const criteriaItems = computed(() => {
  if (!correction.value) return [];
  const c = correction.value.criteria_scores;
  return [
    {
      label: "Structure",
      score: c.structure_score,
      feedback: c.structure_feedback,
      max: 5,
    },
    {
      label: "Cohésion",
      score: c.cohesion_score,
      feedback: c.cohesion_feedback,
      max: 4,
    },
    {
      label: "Vocabulaire",
      score: c.vocabulary_score,
      feedback: c.vocabulary_feedback,
      max: 4,
    },
    {
      label: "Grammaire",
      score: c.grammar_score,
      feedback: c.grammar_feedback,
      max: 3,
    },
    { label: "Tâches", score: c.task_score, feedback: c.task_feedback, max: 4 },
  ];
});

// ── Chrono (60 minutes, comme à l'examen) ──
const timeLeft = ref(60 * 60);
let timerInterval: ReturnType<typeof setInterval> | null = null;

const formattedTime = computed(() => {
  const m = Math.floor(timeLeft.value / 60);
  const s = timeLeft.value % 60;
  return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
});

onMounted(() => {
  timerInterval = setInterval(() => {
    if (timeLeft.value <= 0) {
      if (timerInterval) clearInterval(timerInterval);
      toast.add({
        severity: "warn",
        summary: "Temps écoulé !",
        detail: "Soumettez vos 3 tâches.",
        life: 6000,
      });
      return;
    }
    timeLeft.value--;
  }, 1000);
});

onUnmounted(() => {
  if (timerInterval) clearInterval(timerInterval);
});

// ── Utilitaires ──
function wc(text: string) {
  return text.trim() ? text.trim().split(/\s+/).length : 0;
}

function wcClass(count: number, min: number, max: number) {
  if (count < min) return "text-red-500";
  if (count > max) return "text-amber-500";
  return "text-emerald-600 dark:text-emerald-400";
}

function isTaskDone(i: number) {
  const t = tasksMeta.value[i];
  return t ? wc(answers[t.key]) >= t.min : false;
}

function insertChar(ch: string) {
  const writers = [task1Writer.value, task2Writer.value, task3Writer.value];
  writers[activeTask.value]?.insert(ch);
}

// ── Soumettre les 3 tâches puis lancer la correction IA de la série ──
async function submitAll() {
  const [t0, t1, t2] = props.tasks;
  if (!t0 || !t1 || !t2) return;
  submitting.value = true;
  try {
    // 1. Enregistrer les 3 textes (une seule fois, même si l'élève réessaie)
    if (savedIds.value.length !== 3) {
      const saved = await Promise.all(
        [
          { task: t0, text: answers.task1 },
          { task: t1, text: answers.task2 },
          { task: t2, text: answers.task3 },
        ].map(({ task, text }) =>
          post<any>(`/v1/written-expressions/attempts/${props.attemptId}`, {
            task_id: task.id,
            text_content: text,
          }),
        ),
      );
      savedIds.value = saved.map((r) => r.data?.id ?? r.id);
    }

    // 2. Correction combinée des 3 tâches (1 crédit, débité seulement si elle réussit)
    try {
      await post(`/v1/written-expressions/${savedIds.value[0]}/ai-correction`);
    } catch (err: any) {
      // Correction déjà faite (la réponse précédente s'était perdue) : on la récupère
      const msg = String(err?.data?.message ?? err?.data?.detail ?? "");
      if (!msg.includes("déjà une correction")) throw err;
    }

    // 3. Lire les 3 corrections (une par tâche, avec son texte corrigé)
    const corrections = await Promise.all(
      savedIds.value.map((id) =>
        get<{ data: AICorrectionResponse | null }>(
          `/v1/written-expressions/${id}/ai-correction`,
        ).then((r) => r.data ?? null),
      ),
    );
    correction.value = toDisplay(corrections);
    if (timerInterval) clearInterval(timerInterval);
  } catch (err: any) {
    toast.add({
      severity: "error",
      summary: "Correction impossible",
      detail:
        (err?.data?.message ??
          err?.data?.detail ??
          "Une erreur est survenue.") +
        " Vos textes sont enregistrés : vous pouvez réessayer.",
      life: 6000,
    });
  } finally {
    submitting.value = false;
  }
}

// Les 3 corrections partagent la note et les critères ; seul le texte corrigé change
function toDisplay(
  list: (AICorrectionResponse | null)[],
): EECombinedCorrectionResponse | null {
  const ref0 = list.find((c) => c !== null);
  if (!ref0) return null;
  const feedback = (c: AICorrectionResponse | null) => ({
    corrected_text: c?.corrected_text ?? "",
    main_strengths: [],
    main_weaknesses: [],
  });
  return {
    global_assessment: {
      overall_score: ref0.overall_score ?? 0,
      cecrl_level: ref0.cecrl_level ?? "-",
      appreciation: ref0.appreciation ?? "",
    },
    criteria_scores: {
      structure_score: ref0.structure_score ?? 0,
      structure_feedback: ref0.structure_feedback ?? "",
      cohesion_score: ref0.cohesion_score ?? 0,
      cohesion_feedback: ref0.cohesion_feedback ?? "",
      vocabulary_score: ref0.vocabulary_score ?? 0,
      vocabulary_feedback: ref0.vocabulary_feedback ?? "",
      grammar_score: ref0.grammar_score ?? 0,
      grammar_feedback: ref0.grammar_feedback ?? "",
      task_score: ref0.task_score ?? 0,
      task_feedback: ref0.task_feedback ?? "",
    },
    task_feedbacks: {
      task1: feedback(list[0] ?? null),
      task2: feedback(list[1] ?? null),
      task3: feedback(list[2] ?? null),
    },
    corrections: (ref0.corrections_json as any)?.corrections ?? [],
    suggestions: (ref0.suggestions_json as any)?.suggestions ?? [],
  };
}

// ── Télécharger PDF ──
async function downloadPdf() {
  generatingPdf.value = true;
  try {
    const t0 = props.tasks[0];
    const t1 = props.tasks[1];
    const t2 = props.tasks[2];

    const html = `
      <html><head><meta charset="utf-8"><style>
        body { font-family: Arial, sans-serif; padding: 40px; color: #1a1a1a; }
        h1 { font-size: 20px; border-bottom: 2px solid #c00; padding-bottom: 8px; margin-bottom: 24px; }
        h2 { font-size: 15px; color: #c00; margin: 24px 0 8px; }
        .instruction { background: #f5f5f5; border-left: 3px solid #c00; padding: 10px 14px; font-size: 13px; margin-bottom: 12px; }
        .answer { border: 1px solid #ddd; padding: 14px; border-radius: 6px; font-size: 13px; line-height: 1.8; white-space: pre-wrap; min-height: 80px; }
        .meta { font-size: 11px; color: #888; margin-bottom: 16px; }
      </style></head><body>
        <h1>Expression Écrite - Devoir</h1>
        <div class="meta">${new Date().toLocaleDateString("fr-FR")}</div>

        <h2>Tâche 1 - Message</h2>
        <div class="instruction">${t0?.instruction_text ?? ""}</div>
        <div class="answer">${answers.task1 || "(non rédigé)"}</div>

        <h2>Tâche 2 - Narration</h2>
        <div class="instruction">${t1?.instruction_text ?? ""}</div>
        <div class="answer">${answers.task2 || "(non rédigé)"}</div>

        <h2>Tâche 3 - Argumentation</h2>
        <div class="instruction">${t2?.title ?? ""}</div>
        ${t2?.document_1 ? `<div class="instruction"><strong>Document 1 :</strong> ${t2.document_1}</div>` : ""}
        ${t2?.document_2 ? `<div class="instruction"><strong>Document 2 :</strong> ${t2.document_2}</div>` : ""}
        <div class="answer">${answers.task3 || "(non rédigé)"}</div>
      </body></html>
    `;
    const blob = new Blob([html], { type: "text/html" });
    const url = URL.createObjectURL(blob);
    const win = window.open(url, "_blank");
    win?.print();
    setTimeout(() => URL.revokeObjectURL(url), 5000);
  } finally {
    generatingPdf.value = false;
  }
}
</script>

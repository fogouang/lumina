<template>
  <div class="flex flex-col gap-5">
    <!-- ── Bilan global ── -->
    <section
      class="featured-panel relative overflow-hidden rounded-card p-6 text-white shadow-brand sm:p-8"
    >
      <div
        class="relative z-10 flex flex-col items-center gap-6 text-center lg:flex-row lg:items-center lg:text-left"
      >
        <div class="shrink-0">
          <p
            class="font-heading text-6xl font-extrabold leading-none tabular-nums"
          >
            {{ formatScore(ga.overall_score)
            }}<span class="text-2xl text-white/60">/20</span>
          </p>
          <div
            class="mt-3 flex flex-wrap justify-center gap-2 lg:justify-start"
          >
            <span
              class="rounded-full bg-accent-400 px-3 py-1 font-heading text-sm font-extrabold text-primary-950"
            >
              {{ nclc }}
            </span>
            <span
              class="rounded-full bg-white/15 px-3 py-1 font-heading text-sm font-bold"
            >
              Niveau {{ ga.cecrl_level }}
            </span>
          </div>
        </div>
        <p
          v-if="ga.appreciation"
          class="max-w-2xl text-sm leading-relaxed text-white/85 sm:text-[0.9375rem]"
        >
          {{ ga.appreciation }}
        </p>
      </div>
    </section>

    <!-- Critères + conseils -->
    <div class="grid grid-cols-1 gap-5 lg:grid-cols-5">
      <section
        class="rounded-card border border-line bg-card p-5 shadow-soft lg:col-span-3"
      >
        <h3 class="mb-4 font-heading text-sm font-bold text-ink">
          Détail de la note
        </h3>
        <div class="flex flex-col gap-2">
          <div
            v-for="c in criteria"
            :key="c.key"
            class="rounded-2xl border border-line"
          >
            <button
              type="button"
              class="flex w-full items-center gap-3 px-3.5 py-2.5 text-left"
              :aria-expanded="openCriterion === c.key"
              @click="openCriterion = openCriterion === c.key ? null : c.key"
            >
              <span class="w-24 shrink-0 text-sm font-semibold text-ink">{{
                c.label
              }}</span>
              <span class="h-2 flex-1 overflow-hidden rounded-full bg-line">
                <span
                  class="block h-full rounded-full bg-linear-to-r from-primary-400 to-primary-700"
                  :style="{
                    width: `${Math.min(100, (c.score / c.max) * 100)}%`,
                  }"
                />
              </span>
              <span
                class="w-12 shrink-0 text-right font-heading text-sm font-extrabold tabular-nums text-primary"
              >
                {{ formatScore(c.score)
                }}<span class="text-xs font-semibold text-faint"
                  >/{{ c.max }}</span
                >
              </span>
              <i
                class="pi pi-angle-down text-xs text-faint transition-transform duration-200"
                :class="openCriterion === c.key ? 'rotate-180' : ''"
              />
            </button>
            <p
              v-if="openCriterion === c.key && c.feedback"
              class="border-t border-line px-3.5 py-3 text-sm leading-relaxed text-muted"
            >
              {{ c.feedback }}
            </p>
          </div>
        </div>
      </section>

      <section
        v-if="suggestions.length"
        class="rounded-card border border-accent-200 bg-accent-50 p-5 shadow-soft lg:col-span-2 dark:border-accent-500/25 dark:bg-accent-500/10"
      >
        <h3
          class="mb-4 flex items-center gap-2 font-heading text-sm font-bold text-ink"
        >
          <i class="pi pi-lightbulb text-accent-700 dark:text-accent-300" /> Vos
          priorités
        </h3>
        <ol class="flex flex-col gap-2.5">
          <li
            v-for="(s, i) in suggestions"
            :key="i"
            class="flex items-start gap-2.5"
          >
            <span
              class="grid size-6 shrink-0 place-items-center rounded-full brand-gradient text-xs font-bold text-white"
            >
              {{ i + 1 }}
            </span>
            <p class="text-sm leading-relaxed text-ink">{{ s }}</p>
          </li>
        </ol>
      </section>
    </div>

    <!-- ── Onglets des tâches ── -->
    <div
      class="flex gap-1.5 overflow-x-auto rounded-2xl border border-line bg-card p-1.5 shadow-soft"
    >
      <button
        v-for="(t, i) in TASKS"
        :key="t.key"
        type="button"
        class="flex min-w-max flex-1 items-center justify-center gap-2 rounded-xl px-4 py-2.5 text-sm font-semibold transition-colors"
        :class="
          activeTask === i
            ? 'brand-gradient text-white shadow-brand'
            : 'text-muted hover:bg-card-2 hover:text-ink'
        "
        @click="activeTask = i"
      >
        {{ t.label }}
        <span class="hidden opacity-80 sm:inline">· {{ t.name }}</span>
      </button>
    </div>

    <!-- ── Tâche active ── -->
    <section
      class="overflow-hidden rounded-card border border-line bg-card shadow-soft"
    >
      <!-- En-tête -->
      <div
        class="flex flex-wrap items-center gap-3 border-b border-line px-5 py-4"
      >
        <span
          class="rounded-md bg-primary px-2 py-1 font-heading text-[0.65rem] font-extrabold uppercase tracking-wider text-white"
        >
          {{ nclc }}
        </span>
        <h3 class="font-heading text-base font-bold text-ink">
          {{ task.label }} · {{ task.name }}
        </h3>
        <span
          class="ml-auto font-mono text-xs font-semibold tabular-nums"
          :class="wordClass(wordCount, task.min, task.max)"
        >
          {{ wordCount }} mots · attendu {{ task.min }}–{{ task.max }}
        </span>
      </div>

      <div class="flex flex-col gap-4 p-5">
        <!-- Sujet -->
        <div
          class="rounded-2xl border border-line bg-card-2/50 px-4 py-3 text-sm leading-relaxed text-ink"
        >
          <span class="font-bold">Sujet :</span> {{ subjects[activeTask] }}
        </div>
        <div
          v-if="activeTask === 2 && documents?.length"
          class="grid grid-cols-1 gap-3 md:grid-cols-2"
        >
          <div
            v-for="(doc, d) in documents"
            :key="d"
            class="rounded-2xl border border-line bg-card p-4"
          >
            <p
              class="mb-1.5 text-[0.65rem] font-bold uppercase tracking-wider text-primary"
            >
              Document {{ d + 1 }}
            </p>
            <p class="text-sm leading-relaxed text-ink">{{ doc }}</p>
          </div>
        </div>

        <!-- Éléments de la consigne -->
        <div v-if="consigneElements.length" class="flex flex-col gap-2">
          <p class="text-sm font-semibold text-ink">
            Éléments de la consigne :
            <span
              class="tabular-nums"
              :class="
                consigneDone === consigneElements.length
                  ? 'text-emerald-600 dark:text-emerald-400'
                  : 'text-red-600 dark:text-red-400'
              "
            >
              {{ consigneDone }}/{{ consigneElements.length }}
            </span>
          </p>
          <div class="flex flex-wrap gap-2">
            <span
              v-for="(el, i) in consigneElements"
              :key="i"
              v-tooltip.top="el.comment || undefined"
              class="inline-flex items-center gap-1.5 rounded-full px-3 py-1 text-xs font-semibold"
              :class="
                el.present
                  ? 'bg-emerald-100 text-emerald-700 dark:bg-emerald-500/15 dark:text-emerald-300'
                  : 'bg-red-100 text-red-700 dark:bg-red-500/15 dark:text-red-300'
              "
            >
              <i
                :class="el.present ? 'pi pi-check' : 'pi pi-times'"
                class="text-[0.6rem]"
              />
              {{ el.element }}
            </span>
          </div>
        </div>

        <!-- Choix de la vue -->
        <div class="flex flex-wrap gap-1.5 border-b border-line">
          <button
            v-for="v in views"
            :key="v.key"
            type="button"
            class="-mb-px border-b-2 px-3.5 py-2 text-sm font-semibold transition-colors"
            :class="
              view === v.key
                ? 'border-primary text-primary'
                : 'border-transparent text-muted hover:text-ink'
            "
            @click="view = v.key"
          >
            <i :class="v.icon" class="mr-1.5 text-xs" />{{ v.label }}
          </button>
        </div>

        <!-- Vue 1 : copie annotée -->
        <div
          v-if="view === 'annotated'"
          class="grid grid-cols-1 gap-5 lg:grid-cols-[minmax(0,1fr)_20rem]"
        >
          <div class="flex flex-col gap-4">
            <div v-for="(part, p) in parts" :key="p">
              <p
                v-if="part.label"
                class="mb-1.5 flex items-center gap-2 text-[0.65rem] font-bold uppercase tracking-wider text-primary"
              >
                {{ part.label }}
                <span
                  v-if="part.min"
                  class="font-mono normal-case tracking-normal"
                  :class="
                    wordClass(
                      countWords(studentText.slice(part.from, part.to)),
                      part.min,
                      part.max,
                    )
                  "
                >
                  · {{ countWords(studentText.slice(part.from, part.to)) }} mots
                  ({{ part.min }}–{{ part.max }})
                </span>
              </p>
              <p
                class="whitespace-pre-wrap text-[0.9375rem] leading-8 text-ink"
              >
                <template
                  v-for="(seg, s) in segments(
                    studentText,
                    notes,
                    part.from,
                    part.to,
                  )"
                  :key="s"
                >
                  <span
                    v-if="seg.note"
                    :id="`mark-${seg.note.id}`"
                    class="cursor-pointer rounded-sm px-0.5 transition-shadow"
                    :class="[
                      markClass(seg.note.kind),
                      activeNote === seg.note.id
                        ? 'ring-2 ring-primary/40'
                        : '',
                    ]"
                    @click="focusNote(seg.note.id, 'note')"
                    >{{ seg.text
                    }}<sup
                      class="ml-0.5 inline-grid size-4 place-items-center rounded-full align-super text-[0.55rem] font-bold text-white"
                      :class="supClass(seg.note.kind)"
                      >{{
                        seg.note.kind === "strength" ? "✓" : seg.note.num
                      }}</sup
                    ></span
                  >

                  <template v-else>{{ seg.text }}</template>
                </template>
              </p>
            </div>
            <p v-if="!studentText.trim()" class="text-sm italic text-faint">
              Tâche non rédigée.
            </p>
          </div>

          <!-- Marge : notes -->
          <aside
            class="flex flex-col gap-2.5 lg:max-h-152 lg:overflow-y-auto lg:pr-1"
          >
            <div
              v-if="categorySummary.length"
              class="flex flex-wrap gap-1.5 pb-1"
            >
              <span
                v-for="[cat, n] in categorySummary"
                :key="cat"
                class="rounded-full bg-red-100 px-2 py-0.5 text-[0.6875rem] font-bold text-red-700 dark:bg-red-500/15 dark:text-red-300"
              >
                {{ n }} · {{ cat }}
              </span>
            </div>
            <p v-if="!notes.length" class="text-sm text-faint">
              Aucune remarque pour cette tâche.
            </p>
            <button
              v-for="n in notes"
              :id="`note-${n.id}`"
              :key="n.id"
              type="button"
              class="flex items-start gap-2.5 rounded-2xl border p-3 text-left transition-colors"
              :class="
                activeNote === n.id
                  ? 'border-primary/40 bg-primary/5'
                  : 'border-line bg-card hover:bg-card-2/60'
              "
              @click="focusNote(n.id, 'mark')"
            >
              <span
                class="mt-0.5 grid size-5 shrink-0 place-items-center rounded-full text-[0.65rem] font-bold text-white"
                :class="n.start >= 0 ? supClass(n.kind) : 'bg-faint'"
              >
                {{ n.kind === "strength" ? "✓" : n.num }}
              </span>
              <span class="min-w-0 flex-1">
                <span v-if="n.kind === 'error'" class="block text-sm">
                  <span
                    class="font-semibold text-red-600 line-through decoration-red-400 dark:text-red-400"
                    >{{ n.excerpt }}</span
                  >
                  <i
                    class="pi pi-arrow-right mx-1.5 text-[0.6rem] text-faint"
                  />
                  <span
                    class="font-semibold text-emerald-700 dark:text-emerald-400"
                    >{{ n.correction }}</span
                  >
                </span>
                <span
                  v-else
                  class="block text-sm font-semibold text-emerald-700 dark:text-emerald-400"
                  >Point fort</span
                >
                <span
                  v-if="n.explanation"
                  class="mt-1 block text-xs leading-relaxed text-muted"
                  >{{ n.explanation }}</span
                >
                <span class="mt-1.5 flex flex-wrap items-center gap-1.5">
                  <span
                    v-if="n.notion || n.category"
                    class="inline-flex items-center gap-1 rounded-full bg-card-2 px-2 py-0.5 text-[0.65rem] font-bold text-muted"
                  >
                    {{
                      notionLabel(n.notion) ??
                      categoryLabel(n.category ?? "autre")
                    }}
                  </span>
                  <span
                    v-if="n.notion"
                    role="button"
                    tabindex="0"
                    class="inline-flex items-center gap-1 rounded-full bg-primary/10 px-2 py-0.5 text-[0.65rem] font-bold text-primary hover:bg-primary/20"
                    @click.stop="lessonNotion = n.notion"
                    @keydown.enter.stop="lessonNotion = n.notion"
                  >
                    <i class="pi pi-book text-[0.55rem]" /> Revoir la leçon
                  </span>
                </span>
              </span>
            </button>
          </aside>
        </div>

        <!-- Vue 2 : copie corrigée (comparaison mot à mot) -->
        <div v-else-if="view === 'corrected'">
          <p class="mb-3 flex flex-wrap items-center gap-3 text-xs text-muted">
            <span class="inline-flex items-center gap-1.5">
              <span
                class="rounded bg-red-100 px-1.5 text-red-700 line-through dark:bg-red-500/15 dark:text-red-300"
                >mot</span
              >
              retiré
            </span>
            <span class="inline-flex items-center gap-1.5">
              <span
                class="rounded bg-emerald-100 px-1.5 text-emerald-800 dark:bg-emerald-500/15 dark:text-emerald-300"
                >mot</span
              >
              corrigé
            </span>
          </p>
          <p
            class="whitespace-pre-wrap rounded-2xl bg-card-2/50 p-4 text-[0.9375rem] leading-8 text-ink"
          >
            <template v-for="(d, i) in diff" :key="i">
              <span
                v-if="d.type === 'del' && d.text.trim()"
                class="rounded bg-red-100 px-0.5 text-red-700 line-through dark:bg-red-500/15 dark:text-red-300"
                >{{ d.text }}</span
              >
              <span
                v-else-if="d.type === 'ins'"
                class="rounded bg-emerald-100 px-0.5 text-emerald-800 dark:bg-emerald-500/15 dark:text-emerald-300"
                >{{ d.text }}</span
              >
              <template v-else-if="d.type === 'eq'">{{ d.text }}</template>
            </template>
          </p>
        </div>

        <!-- Vue 3 : copie modèle -->
        <div
          v-else-if="view === 'model'"
          class="grid grid-cols-1 gap-5 lg:grid-cols-[minmax(0,1fr)_20rem]"
        >
          <div>
            <p
              class="mb-3 rounded-2xl border border-primary/20 bg-primary/5 px-4 py-2.5 text-xs leading-relaxed text-ink"
            >
              Une autre façon de traiter ce sujet, au niveau NCLC 9. Comparez-la
              à votre copie : ce n'est pas la correction de votre texte.
            </p>
            <p class="whitespace-pre-wrap text-[0.9375rem] leading-8 text-ink">
              <template
                v-for="(seg, s) in segments(modelText, modelNotes)"
                :key="s"
              >
                <span
                  v-if="seg.note"
                  :id="`mark-${seg.note.id}`"
                  class="cursor-pointer rounded-sm px-0.5"
                  :class="[
                    markClass('model'),
                    activeNote === seg.note.id ? 'ring-2 ring-primary/40' : '',
                  ]"
                  @click="focusNote(seg.note.id, 'note')"
                  >{{ seg.text
                  }}<sup
                    class="ml-0.5 inline-grid size-4 place-items-center rounded-full bg-primary align-super text-[0.55rem] font-bold text-white"
                    >{{ seg.note.num }}</sup
                  ></span
                >
                <template v-else>{{ seg.text }}</template>
              </template>
            </p>
            <p class="mt-2 text-right font-mono text-xs text-faint">
              {{ countWords(modelText) }} mots
            </p>
          </div>
          <aside class="flex flex-col gap-2.5">
            <p
              class="text-[0.65rem] font-bold uppercase tracking-widest text-faint"
            >
              Pourquoi ça marche
            </p>
            <button
              v-for="n in modelNotes"
              :id="`note-${n.id}`"
              :key="n.id"
              type="button"
              class="flex items-start gap-2.5 rounded-2xl border p-3 text-left transition-colors"
              :class="
                activeNote === n.id
                  ? 'border-primary/40 bg-primary/5'
                  : 'border-line bg-card hover:bg-card-2/60'
              "
              @click="focusNote(n.id, 'mark')"
            >
              <span
                class="mt-0.5 grid size-5 shrink-0 place-items-center rounded-full bg-primary text-[0.65rem] font-bold text-white"
              >
                {{ n.num }}
              </span>
              <span class="text-xs leading-relaxed text-muted">{{
                n.explanation
              }}</span>
            </button>
          </aside>
        </div>

        <!-- Pour viser le niveau suivant -->
        <div
          v-if="nextLevel && nextLevel.actions?.length"
          class="rounded-2xl border border-accent-200 bg-accent-50 p-4 dark:border-accent-500/25 dark:bg-accent-500/10"
        >
          <p class="mb-2 font-heading text-sm font-bold text-ink">
            Pour viser le {{ nextLevel.target ?? "niveau suivant" }}
          </p>
          <ul class="flex flex-col gap-1.5">
            <li
              v-for="(a, i) in nextLevel.actions"
              :key="i"
              class="flex items-start gap-2 text-sm leading-relaxed text-ink"
            >
              <i
                class="pi pi-arrow-up-right mt-1 shrink-0 text-xs text-accent-700 dark:text-accent-300"
              />
              {{ a }}
            </li>
          </ul>
        </div>
      </div>
    </section>
    <AiCostBadge
      v-if="correction.usage && !costHidden"
      v-model:hidden="costHidden"
      :usage="correction.usage"
    />

    <LessonDrawer v-model:notion="lessonNotion" />

    <slot name="actions" />
  </div>
</template>

<script setup lang="ts">
import type { EECombinedCorrectionResponse } from "#shared/api/models/EECombinedCorrectionResponse";
import { notionLabel } from "~/utils/grammarNotions";
import AiCostBadge from "~/components/dev/AiCostBadge.vue";
import LessonDrawer from "~/components/lessons/LessonDrawer.vue";

const props = defineProps<{
  correction: EECombinedCorrectionResponse;
  texts: string[]; // copies du candidat, tâches 1 à 3
  subjects: string[]; // consignes des tâches 1 à 3
  documents?: string[]; // tâche 3 : document 1 et document 2
}>();

const TASKS = [
  { key: "task1", label: "Tâche 1", name: "Message", min: 60, max: 120 },
  {
    key: "task2",
    label: "Tâche 2",
    name: "Récit ou article",
    min: 120,
    max: 150,
  },
  {
    key: "task3",
    label: "Tâche 3",
    name: "Synthèse et opinion",
    min: 120,
    max: 180,
  },
] as const;

const CATEGORY_LABELS: Record<string, string> = {
  orthographe: "Orthographe",
  accord: "Accord",
  conjugaison: "Conjugaison",
  grammaire: "Grammaire",
  vocabulaire: "Vocabulaire",
  ponctuation: "Ponctuation",
  registre: "Registre",
  structure: "Structure",
  autre: "Autre",
};

const activeTask = ref(0);
const view = ref<"annotated" | "corrected" | "model">("annotated");
const activeNote = ref<string | null>(null);
const openCriterion = ref<string | null>(null);
const costHidden = ref(false);

// Fiche de remise à niveau ouverte depuis une faute (null = fermée)
const lessonNotion = ref<string | null>(null);

watch(activeTask, () => {
  view.value = "annotated";
  activeNote.value = null;
});

// ── Bilan ─────────────────────────────────────────────────────
const ga = computed(() => props.correction.global_assessment);
const nclc = computed(() => nclcFor(Math.round(ga.value.overall_score)));
const suggestions = computed(() =>
  (props.correction.suggestions ?? []).slice(0, 5),
);

const criteria = computed(() => {
  const c = props.correction.criteria_scores;
  return [
    {
      key: "structure",
      label: "Structure",
      score: c.structure_score,
      max: 5,
      feedback: c.structure_feedback ?? "",
    },
    {
      key: "cohesion",
      label: "Cohésion",
      score: c.cohesion_score,
      max: 4,
      feedback: c.cohesion_feedback ?? "",
    },
    {
      key: "vocabulary",
      label: "Vocabulaire",
      score: c.vocabulary_score,
      max: 4,
      feedback: c.vocabulary_feedback ?? "",
    },
    {
      key: "grammar",
      label: "Grammaire",
      score: c.grammar_score,
      max: 3,
      feedback: c.grammar_feedback ?? "",
    },
    {
      key: "task",
      label: "Tâches",
      score: c.task_score,
      max: 4,
      feedback: c.task_feedback ?? "",
    },
  ];
});

// ── Tâche active ──────────────────────────────────────────────
const task = computed(() => TASKS[activeTask.value] ?? TASKS[0]);
const feedback = computed(
  () => props.correction.task_feedbacks?.[task.value.key] ?? null,
);
const studentText = computed(() => props.texts[activeTask.value] ?? "");
const wordCount = computed(() => countWords(studentText.value));
const consigneElements = computed(
  () => feedback.value?.consigne_elements ?? [],
);
const consigneDone = computed(
  () => consigneElements.value.filter((e) => e.present).length,
);
const nextLevel = computed(() => feedback.value?.next_level ?? null);
const modelText = computed(() => feedback.value?.model_answer?.text ?? "");

const views = computed(() => [
  {
    key: "annotated" as const,
    label: "Ma copie annotée",
    icon: "pi pi-pencil",
  },
  ...(feedback.value?.corrected_text
    ? [
        {
          key: "corrected" as const,
          label: "Ma copie corrigée",
          icon: "pi pi-check-square",
        },
      ]
    : []),
  ...(modelText.value
    ? [{ key: "model" as const, label: "Copie modèle", icon: "pi pi-star" }]
    : []),
]);

// Erreurs de la tâche active. Anciennes corrections sans numéro de tâche :
// on garde celles dont le passage se trouve dans ce texte.
const taskErrors = computed(() => {
  const all = props.correction.corrections ?? [];
  const hasTaskInfo = all.some((c) => c.task !== null && c.task !== undefined);
  return hasTaskInfo
    ? all.filter((c) => String(c.task) === String(activeTask.value + 1))
    : all.filter((c) => c.error && studentText.value.includes(c.error));
});

const notes = computed(() =>
  anchor(studentText.value, [
    ...taskErrors.value.map((e) => ({
      kind: "error" as const,
      excerpt: e.error,
      correction: e.correction,
      explanation: e.explanation ?? "",
      category: e.category ?? null,
      notion: e.notion ?? null,
    })),
    ...(feedback.value?.highlights ?? []).map((h) => ({
      kind: "strength" as const,
      excerpt: h.excerpt,
      correction: "",
      explanation: h.explanation ?? "",
      category: null,
      notion: null,
    })),
  ]),
);

const modelNotes = computed(() =>
  anchor(
    modelText.value,
    (feedback.value?.model_answer?.notes ?? []).map((n) => ({
      kind: "model" as const,
      excerpt: n.excerpt,
      correction: "",
      explanation: n.explanation ?? "",
      category: null,
    })),
  ),
);

const categorySummary = computed(() => {
  const counts: Record<string, number> = {};
  for (const n of notes.value) {
    if (n.kind !== "error") continue;
    const label = notionLabel(n.notion) ?? categoryLabel(n.category ?? "autre");
    counts[label] = (counts[label] ?? 0) + 1;
  }
  return Object.entries(counts).sort((a, b) => b[1] - a[1]);
});

// Tâche 3 : titre, synthèse (40-60 mots) et opinion (80-120 mots)
const parts = computed(() => {
  const text = studentText.value;
  const whole = [{ label: "", from: 0, to: text.length, min: 0, max: 0 }];
  if (activeTask.value !== 2) return whole;

  const start = (feedback.value?.opinion_start ?? "").trim();
  const opinionAt = start ? text.indexOf(start) : -1;
  if (opinionAt <= 0) return whole;

  const firstBreak = text.indexOf("\n");
  const firstLine = firstBreak > 0 ? text.slice(0, firstBreak).trim() : "";
  const hasTitle =
    !!firstLine &&
    firstBreak < opinionAt &&
    countWords(firstLine) <= 12 &&
    !/[.!]$/.test(firstLine);
  const synthesisFrom = hasTitle ? firstBreak : 0;

  return [
    ...(hasTitle
      ? [{ label: "Titre", from: 0, to: firstBreak, min: 0, max: 0 }]
      : []),
    { label: "Synthèse", from: synthesisFrom, to: opinionAt, min: 40, max: 60 },
    { label: "Opinion", from: opinionAt, to: text.length, min: 80, max: 120 },
  ];
});

// Comparaison mot à mot entre la copie et sa version corrigée
const diff = computed(() =>
  diffWords(studentText.value, feedback.value?.corrected_text ?? ""),
);

// ── Ancrage des notes dans un texte ───────────────────────────
function anchor<T extends { excerpt: string; kind: string }>(
  text: string,
  items: T[],
) {
  const used: [number, number][] = [];
  const located = items.map((item) => {
    const needle = (item.excerpt ?? "").trim();
    let start = needle ? text.indexOf(needle) : -1;
    while (
      start !== -1 &&
      used.some(([a, b]) => start < b && start + needle.length > a)
    ) {
      start = text.indexOf(needle, start + 1);
    }
    if (start !== -1) used.push([start, start + needle.length]);
    return { ...item, start, end: start === -1 ? -1 : start + needle.length };
  });

  // Ordre de lecture : passages trouvés d'abord, dans l'ordre du texte
  located.sort((a, b) => {
    if (a.start === -1) return 1;
    if (b.start === -1) return -1;
    return a.start - b.start;
  });

  let num = 0;
  return located.map((n, i) => ({
    ...n,
    id: `${activeTask.value}-${n.kind}-${i}`,
    num: n.kind === "strength" ? 0 : ++num,
  }));
}

function segments<N extends { start: number; end: number }>(
  text: string,
  list: N[],
  from = 0,
  to = text.length,
) {
  const out: { text: string; note: N | null }[] = [];
  let pos = from;
  for (const n of list) {
    if (n.start < from || n.end > to || n.start < pos) continue;
    if (n.start > pos) out.push({ text: text.slice(pos, n.start), note: null });
    out.push({ text: text.slice(n.start, n.end), note: n });
    pos = n.end;
  }
  if (pos < to) out.push({ text: text.slice(pos, to), note: null });
  return out;
}

function diffWords(before: string, after: string) {
  const a = before.split(/(\s+)/).filter((t) => t !== "");
  const b = after.split(/(\s+)/).filter((t) => t !== "");
  const n = a.length;
  const m = b.length;
  const lcs = Array.from({ length: n + 1 }, () => new Uint16Array(m + 1));
  for (let i = n - 1; i >= 0; i--) {
    for (let j = m - 1; j >= 0; j--) {
      lcs[i]![j] =
        a[i] === b[j]
          ? lcs[i + 1]![j + 1]! + 1
          : Math.max(lcs[i + 1]![j]!, lcs[i]![j + 1]!);
    }
  }

  const out: { type: "eq" | "del" | "ins"; text: string }[] = [];
  const push = (type: "eq" | "del" | "ins", text: string) => {
    const last = out[out.length - 1];
    if (last && last.type === type) last.text += text;
    else out.push({ type, text });
  };

  let i = 0;
  let j = 0;
  while (i < n && j < m) {
    if (a[i] === b[j]) (push("eq", a[i++]!), j++);
    else if (lcs[i + 1]![j]! >= lcs[i]![j + 1]!) push("del", a[i++]!);
    else push("ins", b[j++]!);
  }
  while (i < n) push("del", a[i++]!);
  while (j < m) push("ins", b[j++]!);
  return out;
}

// ── Interactions ──────────────────────────────────────────────
function focusNote(id: string, target: "note" | "mark") {
  activeNote.value = id;
  nextTick(() => {
    document
      .getElementById(`${target}-${id}`)
      ?.scrollIntoView({ behavior: "smooth", block: "nearest" });
  });
}

// ── Affichage ─────────────────────────────────────────────────
function countWords(text: string): number {
  return text.trim() ? text.trim().split(/\s+/).length : 0;
}

function wordClass(count: number, min: number, max: number): string {
  if (count < min) return "text-red-600 dark:text-red-400";
  if (count > max) return "text-amber-600 dark:text-amber-400";
  return "text-emerald-600 dark:text-emerald-400";
}

function formatScore(n: number | null | undefined): string {
  if (n == null) return "-";
  return Number.isInteger(n) ? String(n) : n.toFixed(1);
}

function nclcFor(score: number): string {
  if (score >= 16) return "NCLC 10";
  if (score >= 14) return "NCLC 9";
  if (score >= 12) return "NCLC 8";
  if (score >= 10) return "NCLC 7";
  if (score >= 7) return "NCLC 6";
  if (score >= 6) return "NCLC 5";
  if (score >= 4) return "NCLC 4";
  return "< NCLC 4";
}

function categoryLabel(cat: string): string {
  return CATEGORY_LABELS[cat] ?? cat;
}

function markClass(kind: string): string {
  if (kind === "error") {
    return "bg-red-50 underline decoration-red-400 decoration-wavy underline-offset-4 dark:bg-red-500/10";
  }
  if (kind === "strength") {
    return "bg-emerald-50 underline decoration-emerald-500 decoration-2 underline-offset-4 dark:bg-emerald-500/10";
  }
  return "bg-primary/10 underline decoration-primary/60 decoration-2 underline-offset-4";
}

function supClass(kind: string): string {
  if (kind === "error") return "bg-red-500";
  if (kind === "strength") return "bg-emerald-500";
  return "bg-primary";
}
</script>

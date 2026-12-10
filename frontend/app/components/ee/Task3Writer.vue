<template>
  <div class="flex flex-col">
    <!-- Mode -->
    <div v-if="!forceExam" class="flex flex-wrap items-center gap-2 border-b border-line bg-card-2/40 px-4 py-2.5">
      <div class="inline-flex rounded-xl border border-line bg-card p-0.5" role="tablist" aria-label="Mode d'écriture">
        <button
          v-for="m in MODES"
          :key="m.key"
          v-tooltip.bottom="m.hint"
          type="button"
          role="tab"
          :aria-selected="mode === m.key"
          class="rounded-lg px-2.5 py-1 text-xs font-semibold transition-colors"
          :class="mode === m.key ? 'brand-gradient text-white' : 'text-muted hover:text-ink'"
          @click="saveMode(m.key)"
        >
          {{ m.label }}
        </button>
      </div>
    </div>

    <!-- Mode examen : page blanche -->
    <Textarea
      v-if="mode === 'exam'"
      v-model="model"
      :rows="14"
      fluid
      aria-label="Votre texte"
      placeholder="Titre, présentation des deux opinions, puis votre opinion…"
      class="rounded-none border-0 text-[0.9375rem] leading-relaxed"
      @focus="onFocus(null, $event)"
    />

    <!-- Modes guidé et autonome : le cadre fixe -->
    <div v-else class="flex flex-col gap-3 p-4">
      <!-- Titre -->
      <div
        class="rounded-2xl border bg-card p-3.5 transition-shadow"
        :class="focused === 'title' ? 'border-primary/40 ring-2 ring-primary/10' : 'border-line'"
      >
        <p class="mb-1.5 flex items-center gap-2 text-xs font-bold text-ink">
          <span class="grid size-5 place-items-center rounded-full brand-gradient text-[0.6rem] text-white">1</span>
          Titre
        </p>
        <p v-if="mode === 'guided'" class="mb-2 text-xs leading-relaxed text-muted">
          Il résume le thème commun aux deux documents, souvent sous forme de question.
        </p>
        <InputText
          v-model="blocks.title"
          fluid
          aria-label="Titre"
          :placeholder="mode === 'guided' ? 'Le télétravail : liberté ou isolement ?' : ''"
          class="text-[0.9375rem]"
          @focus="onFocus('title', $event)"
        />
      </div>

      <!-- Parties 1 et 2 -->
      <div
        v-for="(part, i) in PARTS"
        :key="part.key"
        class="rounded-2xl border bg-card p-3.5 transition-shadow"
        :class="focused === part.key ? 'border-primary/40 ring-2 ring-primary/10' : 'border-line'"
      >
        <div class="mb-1.5 flex items-center justify-between gap-2">
          <p class="flex items-center gap-2 text-xs font-bold text-ink">
            <span class="grid size-5 place-items-center rounded-full brand-gradient text-[0.6rem] text-white">
              {{ i + 2 }}
            </span>
            {{ part.label }}
          </p>
          <span
            class="font-mono text-[0.65rem] font-semibold tabular-nums"
            :class="rangeClass(countWords(blocks[part.key]), part.min, part.max)"
          >
            {{ countWords(blocks[part.key]) }} mots ({{ part.min }}–{{ part.max }})
          </span>
        </div>

        <div v-if="mode === 'guided'" class="mb-2 flex flex-wrap gap-1.5">
          <span
            v-for="step in part.steps"
            :key="step"
            class="rounded-full bg-card-2 px-2 py-0.5 text-[0.6875rem] font-semibold text-muted"
          >
            {{ step }}
          </span>
        </div>

        <Textarea
          v-model="blocks[part.key]"
          :rows="part.rows"
          auto-resize
          fluid
          :aria-label="part.label"
          :placeholder="mode === 'guided' ? part.placeholder : ''"
          class="text-[0.9375rem] leading-relaxed"
          @focus="onFocus(part.key, $event)"
        />

        <div v-if="mode === 'guided'" class="mt-2 flex flex-wrap gap-1.5">
          <button
            v-for="f in part.formulas"
            :key="f"
            type="button"
            class="rounded-full border border-primary/20 bg-primary/5 px-2.5 py-1 text-xs text-primary transition-colors hover:bg-primary/10"
            @click="insertFormula(part.key, f)"
          >
            + {{ f }}
          </button>
        </div>

        <!-- Alertes de la synthèse -->
        <template v-if="part.key === 'synthesis'">
          <p
            v-if="opinionInSynthesis"
            class="mt-2 flex items-start gap-1.5 text-xs font-semibold text-amber-600 dark:text-amber-400"
          >
            <i class="pi pi-exclamation-triangle mt-0.5" />
            La synthèse doit rester neutre : gardez votre avis pour la partie 3.
          </p>
          <p
            v-if="copiedPassage"
            class="mt-2 flex items-start gap-1.5 text-xs font-semibold text-amber-600 dark:text-amber-400"
          >
            <i class="pi pi-exclamation-triangle mt-0.5" />
            <span>Passage recopié d'un document : « {{ copiedPassage }} ». Reformulez avec vos propres mots.</span>
          </p>
        </template>
      </div>
    </div>

    <!-- Total -->
    <div class="flex flex-wrap items-center justify-between gap-2 border-t border-line bg-card-2/50 px-5 py-2.5">
      <span class="font-mono text-xs font-semibold tabular-nums" :class="rangeClass(total, wordMin, wordMax)">
        Total : {{ total }} / {{ wordMax }} mots
      </span>
      <span
        v-if="total >= wordMin"
        class="flex items-center gap-1 text-xs font-semibold text-emerald-600 dark:text-emerald-400"
      >
        <i class="pi pi-check-circle" /> Minimum atteint
      </span>
    </div>
  </div>
</template>

<script setup lang="ts">
const model = defineModel<string>({ default: "" });

const props = defineProps<{
  documents: string[]; // document 1 et document 2
  wordMin: number;
  wordMax: number;
  forceExam?: boolean;
}>();

const MODES = [
  { key: "guided" as const, label: "Guidé", hint: "Le plan, des indications et des formules" },
  { key: "autonomous" as const, label: "Autonome", hint: "Le plan seul, sans aide" },
  { key: "exam" as const, label: "Examen", hint: "Page blanche, comme le jour J" },
];

const PARTS = [
  {
    key: "synthesis" as const,
    label: "Partie 1 · Présenter les deux opinions",
    min: 40,
    max: 60,
    rows: 4,
    steps: ["① Nommer le thème", "② Document 1", "③ Document 2", "Sans votre avis", "Avec vos propres mots"],
    placeholder: "La question de… divise l'opinion. Dans le premier document, … En revanche, …",
    formulas: [
      "La question de",
      "divise l'opinion.",
      "Dans le premier document,",
      "En revanche, le second document",
      "À l'inverse,",
      "se plaint de",
      "juge que",
      "rappelle que",
    ],
  },
    {
    key: "opinion" as const,
    label: "Partie 2 · Votre opinion",
    min: 80,
    max: 120,
    rows: 7,
    steps: [
      "① Position dès la 1re phrase",
      "② Chaque argument : explication + conséquence + exemple",
      "③ Une nuance ou une limite",
      "④ Une courte conclusion",
    ],
    placeholder:
      "À mon avis, … D'abord, … (explication). Par conséquent, … Par exemple, … Toutefois, … En conclusion, …",
    formulas: [
      "À mon avis,",
      "Personnellement, je pense que",
      "D'abord,",
      "En effet,",
      "Par conséquent,",
      "Par exemple,",
      "Ensuite,",
      "Toutefois,",
      "Je reconnais que… Cependant,",
      "En conclusion,",
    ],
  },
];

const { mode: sharedMode, load: loadMode, save: saveMode } = useWritingMode();
const mode = computed(() => (props.forceExam ? "exam" : sharedMode.value));

const blocks = reactive({ title: "", synthesis: "", opinion: "" });

const focused = ref<keyof typeof blocks | null>(null);
let lastInput: HTMLInputElement | HTMLTextAreaElement | null = null;

// ── Texte assemblé (ce que reçoit la page) ─────────────────────
const assembled = computed(() =>
  [blocks.title, blocks.synthesis, blocks.opinion]
    .map((s) => s.trim())
    .filter(Boolean)
    .join("\n\n"),
);

watch(assembled, (text) => {
  if (mode.value !== "exam") model.value = text;
});

onMounted(() => {
  loadMode();
  if (mode.value !== "exam" && model.value.trim()) splitIntoBlocks(model.value);
});

// Retour de la page blanche vers les blocs : on répartit le texte libre
watch(mode, (next, prev) => {
  if (prev === "exam" && next !== "exam" && model.value.trim() && model.value !== assembled.value) {
    splitIntoBlocks(model.value);
  }
});

// Titre = première ligne courte ; synthèse = premier paragraphe ; opinion = le reste
function splitIntoBlocks(text: string) {
  const paragraphs = text.split(/\n\s*\n/).map((p) => p.trim()).filter(Boolean);
  blocks.title = "";
  blocks.synthesis = "";
  blocks.opinion = "";
  if (paragraphs.length && countWords(paragraphs[0]!) <= 12 && !/[.!]$/.test(paragraphs[0]!)) {
    blocks.title = paragraphs.shift()!;
  }
  if (paragraphs.length >= 2) {
    blocks.synthesis = paragraphs.shift()!;
    blocks.opinion = paragraphs.join("\n\n");
  } else {
    blocks.opinion = paragraphs.join("\n\n");
  }
}

// ── Aides ─────────────────────────────────────────────────────
function insertFormula(key: keyof typeof blocks, formula: string) {
  const current = blocks[key];
  blocks[key] = current.trim() ? `${current.trimEnd()} ${formula}` : formula;
}

function onFocus(key: keyof typeof blocks | null, event: FocusEvent) {
  focused.value = key;
  lastInput = event.target as HTMLInputElement | HTMLTextAreaElement;
}

// Caractère spécial inséré à la position du curseur (appelé par la page)
function insert(ch: string) {
  const el = lastInput;
  if (mode.value === "exam" || !focused.value) {
    const pos = el?.selectionStart ?? model.value.length;
    model.value = model.value.slice(0, pos) + ch + model.value.slice(el?.selectionEnd ?? pos);
    return;
  }
  const key = focused.value;
  const current = blocks[key];
  const start = el?.selectionStart ?? current.length;
  const end = el?.selectionEnd ?? current.length;
  blocks[key] = current.slice(0, start) + ch + current.slice(end);
  nextTick(() => {
    el?.focus();
    el?.setSelectionRange(start + ch.length, start + ch.length);
  });
}

defineExpose({ insert });

// ── Compteurs ─────────────────────────────────────────────────
function countWords(text: string): number {
  return text.trim() ? text.trim().split(/\s+/).length : 0;
}

const total = computed(() => countWords(model.value));

function rangeClass(count: number, min: number, max: number): string {
  if (count < min) return "text-red-500";
  if (count > max) return "text-amber-500";
  return "text-emerald-600 dark:text-emerald-400";
}

// ── Contrôles de la synthèse ──────────────────────────────────
const opinionInSynthesis = computed(() =>
  /(^|[\s,.;:!?«(])(je|j['’]|à mon avis|à mon sens|personnellement|selon moi|mon opinion)([\s,.;:!?»)]|$)/i.test(
    blocks.synthesis,
  ),
);

function normalizeWords(text: string): string[] {
  return text
    .toLowerCase()
    .replace(/[’']/g, " ")
    .replace(/[^\p{L}\p{N}\s-]/gu, " ")
    .split(/\s+/)
    .filter(Boolean);
}

// 6 mots consécutifs repris d'un document = passage recopié
const copiedPassage = computed(() => {
  const size = 6;
  const words = normalizeWords(blocks.synthesis);
  if (words.length < size) return "";
  const docGrams = new Set<string>();
  for (const doc of props.documents) {
    const w = normalizeWords(doc);
    for (let i = 0; i + size <= w.length; i++) docGrams.add(w.slice(i, i + size).join(" "));
  }
  for (let i = 0; i + size <= words.length; i++) {
    const gram = words.slice(i, i + size).join(" ");
    if (docGrams.has(gram)) return gram;
  }
  return "";
});
</script>
<template>
  <div class="flex flex-col">
    <!-- Mode et support -->
    <div class="flex flex-wrap items-center gap-2 border-b border-line bg-card-2/40 px-4 py-2.5">
      <div
        v-if="!forceExam"
        class="inline-flex rounded-xl border border-line bg-card p-0.5"
        role="tablist"
        aria-label="Mode d'écriture"
      >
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

      <div v-if="mode !== 'exam'" class="ml-auto flex items-center gap-2">
        <span class="text-xs text-muted">Support</span>
        <Select
          v-model="support"
          :options="SUPPORTS"
          option-label="label"
          option-value="value"
          size="small"
          class="w-44"
          aria-label="Type de texte"
        />
      </div>
    </div>

    <!-- Mode examen : page blanche -->
    <Textarea
      v-if="mode === 'exam'"
      v-model="model"
      :rows="12"
      fluid
      aria-label="Votre texte"
      placeholder="Rédigez votre texte ici…"
      class="rounded-none border-0 text-[0.9375rem] leading-relaxed"
      @focus="onFocus(null, $event)"
    />

    <!-- Modes guidé et autonome : un bloc par partie -->
    <div v-else class="flex flex-col gap-3 p-4">
      <div
        v-for="(b, i) in visibleBlocks"
        :key="b.key"
        class="rounded-2xl border bg-card p-3.5 transition-shadow"
        :class="focused === b.key ? 'border-primary/40 ring-2 ring-primary/10' : 'border-line'"
      >
        <div class="mb-1.5 flex items-center justify-between gap-2">
          <p class="flex items-center gap-2 text-xs font-bold text-ink">
            <span class="grid size-5 place-items-center rounded-full brand-gradient text-[0.6rem] text-white">
              {{ i + 1 }}
            </span>
            {{ b.label }}
          </p>
          <span v-if="b.multiline" class="font-mono text-[0.65rem] tabular-nums text-faint">
            {{ countWords(blocks[b.key]) }} mots
          </span>
        </div>

        <p v-if="mode === 'guided'" class="mb-2 text-xs leading-relaxed text-muted">{{ b.hint }}</p>

        <Textarea
          v-if="b.multiline"
          v-model="blocks[b.key]"
          :rows="b.rows"
          auto-resize
          fluid
          :aria-label="b.label"
          :placeholder="mode === 'guided' ? b.placeholder : ''"
          class="text-[0.9375rem] leading-relaxed"
          @focus="onFocus(b.key, $event)"
        />
        <InputText
          v-else
          v-model="blocks[b.key]"
          fluid
          :aria-label="b.label"
          :placeholder="mode === 'guided' ? b.placeholder : ''"
          class="text-[0.9375rem]"
          @focus="onFocus(b.key, $event)"
        />

        <div v-if="mode === 'guided' && FORMULAS[b.key]?.length" class="mt-2 flex flex-wrap gap-1.5">
          <button
            v-for="f in FORMULAS[b.key]"
            :key="f"
            type="button"
            class="rounded-full border border-primary/20 bg-primary/5 px-2.5 py-1 text-xs text-primary transition-colors hover:bg-primary/10"
            @click="insertFormula(b.key, f)"
          >
            + {{ f }}
          </button>
        </div>
      </div>
    </div>

    <!-- Compteur et alerte sur les temps -->
    <div class="flex flex-wrap items-center justify-between gap-2 border-t border-line bg-card-2/50 px-5 py-2.5">
      <span class="font-mono text-xs font-semibold tabular-nums" :class="wordClass">
        {{ total }} / {{ wordMax }} mots
      </span>
      <span
        v-if="tenseWarning"
        class="flex items-center gap-1.5 text-xs font-semibold text-amber-600 dark:text-amber-400"
      >
        <i class="pi pi-exclamation-triangle" /> {{ tenseWarning }}
      </span>
      <span
        v-else-if="total >= wordMin"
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
  instruction: string;
  wordMin: number;
  wordMax: number;
  forceExam?: boolean;
}>();

const MODES = [
  { key: "guided" as const, label: "Guidé", hint: "Le plan, des indications et des formules" },
  { key: "autonomous" as const, label: "Autonome", hint: "Le plan seul, sans aide" },
  { key: "exam" as const, label: "Examen", hint: "Page blanche, comme le jour J" },
];

const SUPPORTS = [
  { label: "Message de forum", value: "forum" },
  { label: "Article ou blog", value: "article" },
];

const BLOCKS = [
  {
    key: "title" as const,
    label: "Titre",
    hint: "Un titre accrocheur qui résume l'expérience.",
    placeholder: "Une journée inoubliable à…",
    multiline: false,
    rows: 1,
    onlyFor: null,
  },
  {
    key: "salutation" as const,
    label: "Salutation",
    hint: "Sur un forum ou à des amis, on salue les lecteurs.",
    placeholder: "Salut à tous,",
    multiline: false,
    rows: 1,
    onlyFor: "forum",
  },
  {
    key: "setting" as const,
    label: "Introduction",
    hint: "Répondez à quand, qui, où et quoi. Terminez par une phrase d'accroche qui annonce comment l'histoire s'est terminée (« nous avons passé des moments inoubliables »).",
    placeholder: "La semaine dernière, j'ai eu le plaisir de… Ensemble, nous avons passé des moments inoubliables.",
    multiline: true,
    rows: 3,
    onlyFor: null,
  },
  {
    key: "events" as const,
    label: "Développement : comment ça s'est passé",
    hint: "Racontez les étapes avec tout d'abord, ensuite, enfin. Pour chaque étape : l'expérience + un détail + une conséquence + votre impression. Ne racontez pas seulement ce qui s'est passé : montrez ce que vous avez ressenti. Imparfait pour le décor, passé composé pour les actions.",
    placeholder: "Tout d'abord, nous avons… ce qui m'a… J'ai trouvé cela…",
    multiline: true,
    rows: 6,
    onlyFor: null,
  },
  {
    key: "feeling" as const,
    label: "Ce que j'en retiens",
    hint: "Une phrase de bilan sur ce que vous avez ressenti, justifiée par « car » ou « parce que ».",
    placeholder: "Ce qui m'a le plus marqué, c'est…, car…",
    multiline: true,
    rows: 2,
    onlyFor: null,
  },
  {
    key: "conclusion" as const,
    label: "Recommandation",
    hint: "Une recommandation justifiée aux lecteurs.",
    placeholder: "Je vous recommande vivement de…, car…",
    multiline: true,
    rows: 2,
    onlyFor: null,
  },
  {
    key: "signature" as const,
    label: "Clôture et signature",
    hint: "Sur un forum ou à des amis, une formule de fin et votre prénom.",
    placeholder: "À bientôt, Karim",
    multiline: false,
    rows: 1,
    onlyFor: "forum",
  },
];

const FORMULAS: Record<string, string[]> = {
  salutation: ["Salut à tous,", "Bonjour à toutes et à tous,", "Chers amis,"],
  setting: [
    "La semaine dernière,",
    "J'ai eu le plaisir de",
    "en compagnie de",
    "Ensemble, nous avons passé des moments inoubliables.",
  ],
  events: ["Tout d'abord,", "Ensuite,", "Enfin,", "ce qui m'a permis de", "J'ai été impressionné(e) par", "Il faisait"],
  feeling: ["Ce qui m'a le plus marqué, c'est", "J'en garde un souvenir", ", car"],
  conclusion: ["Je vous recommande vivement de", ", car", "Si vous en avez l'occasion,"],
  signature: ["À bientôt,", "À très vite,"],
};

const { mode: sharedMode, load: loadMode, save: saveMode } = useWritingMode();
const mode = computed(() => (props.forceExam ? "exam" : sharedMode.value));
const support = ref(detectSupport(props.instruction));

const blocks = reactive({
  title: "",
  salutation: "",
  setting: "",
  events: "",
  feeling: "",
  conclusion: "",
  signature: "",
});

const focused = ref<keyof typeof blocks | null>(null);
let lastInput: HTMLInputElement | HTMLTextAreaElement | null = null;

const visibleBlocks = computed(() => BLOCKS.filter((b) => !b.onlyFor || b.onlyFor === support.value));

// ── Texte assemblé (ce que reçoit la page) ─────────────────────
const assembled = computed(() => {
  const forum = support.value === "forum";
  return [
    blocks.title,
    forum ? blocks.salutation : "",
    blocks.setting,
    blocks.events,
    blocks.feeling,
    blocks.conclusion,
    forum ? blocks.signature : "",
  ]
    .map((s) => s.trim())
    .filter(Boolean)
    .join("\n\n");
});

watch(assembled, (text) => {
  if (mode.value !== "exam") model.value = text;
});

onMounted(() => {
  loadMode();
  if (mode.value !== "exam" && model.value.trim()) blocks.events = model.value;
});

// Retour de la page blanche vers les blocs : le texte libre va dans le récit
watch(mode, (next, prev) => {
  if (prev === "exam" && next !== "exam" && model.value.trim() && model.value !== assembled.value) {
    for (const key of Object.keys(blocks) as (keyof typeof blocks)[]) blocks[key] = "";
    blocks.events = model.value;
  }
});

// ── Aides ─────────────────────────────────────────────────────
function insertFormula(key: keyof typeof blocks, formula: string) {
  const current = blocks[key];
  if (formula.startsWith(",")) {
    blocks[key] = `${current.trimEnd()}${formula}`;
    return;
  }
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

// ── Compteur et temps du récit ────────────────────────────────
function countWords(text: string): number {
  return text.trim() ? text.trim().split(/\s+/).length : 0;
}

const total = computed(() => countWords(model.value));

const wordClass = computed(() => {
  if (total.value < props.wordMin) return "text-red-500";
  if (total.value > props.wordMax) return "text-amber-500";
  return "text-emerald-600 dark:text-emerald-400";
});

// Récit rédigé au présent : l'erreur de narration la plus fréquente
const tenseWarning = computed(() => {
  const narrative = mode.value === "exam" ? model.value : `${blocks.setting} ${blocks.events}`;
  if (countWords(narrative) < 30) return "";
  const text = narrative.toLowerCase();
  const compose =
    text.match(/\b(ai|as|a|avons|avez|ont|suis|es|est|sommes|êtes|sont)\s+(\w+\s+)?\w+(é|ée|és|ées|i|is|ie|it|u|ue|us|ert|eint|int)\b/g)?.length ?? 0;
  const imparfait = text.match(/\b\w{2,}(ais|ait|ions|iez|aient)\b/g)?.length ?? 0;
  return compose + imparfait < 2
    ? "Votre récit semble au présent : racontez au passé composé et à l'imparfait."
    : "";
});

// ── Lecture de la consigne ────────────────────────────────────
function detectSupport(instruction: string): string {
  const s = instruction.toLowerCase();
  if (/forum|message/.test(s)) return "forum";
  if (/article|blog|blogue|bulletin|magazine|journal|billet|témoignage|site/.test(s)) return "article";
  return "article";
}
</script>
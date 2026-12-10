<template>
  <div class="flex flex-col">
    <!-- Mode, support et registre -->
    <div
      class="flex flex-wrap items-center gap-2 border-b border-line bg-card-2/40 px-4 py-2.5"
    >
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
          :class="
            mode === m.key
              ? 'brand-gradient text-white'
              : 'text-muted hover:text-ink'
          "
          @click="setMode(m.key)"
        >
          {{ m.label }}
        </button>
      </div>

      <div
        v-if="mode !== 'exam'"
        class="ml-auto flex flex-wrap items-center gap-2"
      >
        <span class="text-xs text-muted">Support</span>
        <Select
          v-model="support"
          :options="SUPPORTS"
          option-label="label"
          option-value="value"
          size="small"
          class="w-32"
          aria-label="Type de message"
        />
        <span class="text-xs text-muted">Registre</span>
        <div
          class="inline-flex rounded-xl border border-line bg-card p-0.5"
          role="group"
          aria-label="Registre"
        >
          <button
            v-for="r in REGISTERS"
            :key="r"
            type="button"
            :aria-pressed="register === r"
            class="rounded-lg px-2.5 py-1 text-xs font-bold transition-colors"
            :class="
              register === r
                ? 'bg-primary text-white'
                : 'text-muted hover:text-ink'
            "
            @click="register = r"
          >
            {{ r }}
          </button>
        </div>
      </div>
    </div>

    <!-- Mode examen : page blanche -->
    <Textarea
      v-if="mode === 'exam'"
      v-model="model"
      :rows="12"
      fluid
      aria-label="Votre message"
      placeholder="Rédigez votre message ici…"
      class="rounded-none border-0 text-[0.9375rem] leading-relaxed"
      @focus="onFocus(null, $event)"
    />

    <!-- Modes guidé et autonome : un bloc par partie -->
    <div v-else class="flex flex-col gap-3 p-4">
      <div
        v-for="(b, i) in visibleBlocks"
        :key="b.key"
        class="rounded-2xl border bg-card p-3.5 transition-shadow"
        :class="
          focused === b.key
            ? 'border-primary/40 ring-2 ring-primary/10'
            : 'border-line'
        "
      >
        <div class="mb-1.5 flex items-center justify-between gap-2">
          <p class="flex items-center gap-2 text-xs font-bold text-ink">
            <span
              class="grid size-5 place-items-center rounded-full brand-gradient text-[0.6rem] text-white"
            >
              {{ i + 1 }}
            </span>
            {{ b.label }}
          </p>
          <span
            v-if="b.multiline"
            class="font-mono text-[0.65rem] tabular-nums text-faint"
          >
            {{ countWords(blocks[b.key]) }} mots
          </span>
        </div>

        <p
          v-if="mode === 'guided'"
          class="mb-2 text-xs leading-relaxed text-muted"
        >
          {{ b.hint }}
        </p>

        <Textarea
          v-if="b.multiline"
          v-model="blocks[b.key]"
          :rows="b.rows"
          auto-resize
          fluid
          :aria-label="b.label"
          :placeholder="
            mode === 'guided' ? (formulas(b.key)[0] ?? '') + '…' : ''
          "
          class="text-[0.9375rem] leading-relaxed"
          @focus="onFocus(b.key, $event)"
        />
        <InputText
          v-else
          v-model="blocks[b.key]"
          fluid
          :aria-label="b.label"
          :placeholder="mode === 'guided' ? (formulas(b.key)[0] ?? '') : ''"
          class="text-[0.9375rem]"
          @focus="onFocus(b.key, $event)"
        />

        <div
          v-if="mode === 'guided' && formulas(b.key).length"
          class="mt-2 flex flex-wrap gap-1.5"
        >
          <button
            v-for="f in formulas(b.key)"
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

    <!-- Compteur et alerte de registre -->
    <div
      class="flex flex-wrap items-center justify-between gap-2 border-t border-line bg-card-2/50 px-5 py-2.5"
    >
      <span
        class="font-mono text-xs font-semibold tabular-nums"
        :class="wordClass"
      >
        {{ total }} / {{ wordMax }} mots
      </span>
      <span
        v-if="registerWarning"
        class="flex items-center gap-1.5 text-xs font-semibold text-red-600 dark:text-red-400"
      >
        <i class="pi pi-exclamation-triangle" /> {{ registerWarning }}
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
  forceExam?: boolean; // séquence complète : page blanche imposée
}>();

const MODES = [
  {
    key: "guided" as const,
    label: "Guidé",
    hint: "Le plan, des indications et des formules",
  },
  {
    key: "autonomous" as const,
    label: "Autonome",
    hint: "Le plan seul, sans aide",
  },
  {
    key: "exam" as const,
    label: "Examen",
    hint: "Page blanche, comme le jour J",
  },
];

const SUPPORTS = [
  { label: "Courriel", value: "courriel" },
  { label: "Message", value: "message" },
  { label: "Annonce", value: "annonce" },
];

const REGISTERS = ["tu", "vous"] as const;

const BLOCKS = [
  {
    key: "objet" as const,
    label: "Objet du courriel",
    hint: "Une ligne qui résume le message.",
    multiline: false,
    rows: 1,
    onlyFor: "courriel",
  },
  {
    key: "salutation" as const,
    label: "Salutation",
    hint: "Adaptée au destinataire : « tu » pour un proche, « vous » pour un inconnu, un professeur, un propriétaire ou un service.",
    multiline: false,
    rows: 1,
    onlyFor: null,
  },
  {
    key: "intro" as const,
    label: "Pourquoi j'écris",
    hint: "Une ou deux phrases qui annoncent tout de suite l'objet du message.",
    multiline: true,
    rows: 2,
    onlyFor: null,
  },
  {
    key: "body" as const,
    label: "Les informations demandées",
    hint: "Reprenez chaque élément de la consigne, dans l'ordre, avec des détails concrets : un jour, une heure, un lieu, un prix. Un élément oublié coûte plus cher qu'une faute.",
    multiline: true,
    rows: 5,
    onlyFor: null,
  },
  {
    key: "request" as const,
    label: "Proposition ou demande",
    hint: "Ce que vous attendez du destinataire : une réponse, un rendez-vous, une action. Le conditionnel fait la différence au NCLC 9.",
    multiline: true,
    rows: 2,
    onlyFor: null,
  },
  {
    key: "closing" as const,
    label: "Formule de clôture",
    hint: "Adaptée au registre choisi.",
    multiline: false,
    rows: 1,
    onlyFor: null,
  },
  {
    key: "signature" as const,
    label: "Prénom",
    hint: "Signez avec votre prénom.",
    multiline: false,
    rows: 1,
    onlyFor: null,
  },
];

const FORMULAS: Record<string, { tu: string[]; vous: string[] }> = {
  salutation: {
    tu: ["Salut [prénom],", "Bonjour [prénom], j'espère que tu vas bien !"],
    vous: ["Madame, Monsieur,", "Bonjour Madame,", "Bonjour Monsieur,"],
  },
  intro: {
    tu: [
      "Je t'écris pour te parler de",
      "Suite à ton message,",
      "J'ai une bonne nouvelle à t'annoncer :",
    ],
    vous: [
      "Je vous écris au sujet de",
      "Suite à votre annonce, je me permets de vous contacter.",
      "Je souhaiterais vous informer que",
    ],
  },
  body: {
    tu: ["En effet,", "De plus,", "Par ailleurs,", "Enfin,"],
    vous: ["En effet,", "De plus,", "Par ailleurs,", "Enfin,"],
  },
  request: {
    tu: [
      "Est-ce que tu serais disponible",
      "Je te propose de",
      "Dis-moi si",
      "Réponds-moi avant",
    ],
    vous: [
      "Pourriez-vous m'indiquer",
      "Je vous serais reconnaissant(e) de",
      "Je vous propose de",
      "Seriez-vous disponible",
    ],
  },
  closing: {
    tu: ["À très bientôt,", "Bises,", "À samedi !"],
    vous: [
      "Cordialement,",
      "Bien cordialement,",
      "Dans l'attente de votre réponse, je vous prie d'agréer mes salutations distinguées.",
    ],
  },
};

const support = ref(detectSupport(props.instruction));
const register = ref<"tu" | "vous">(detectRegister(props.instruction));

const blocks = reactive({
  objet: "",
  salutation: "",
  intro: "",
  body: "",
  request: "",
  closing: "",
  signature: "",
});

const focused = ref<keyof typeof blocks | null>(null);
let lastInput: HTMLInputElement | HTMLTextAreaElement | null = null;

const visibleBlocks = computed(() =>
  BLOCKS.filter((b) => !b.onlyFor || b.onlyFor === support.value),
);

const { mode: sharedMode, load: loadMode, save: saveMode } = useWritingMode();
const mode = computed(() => (props.forceExam ? "exam" : sharedMode.value));

// ── Texte assemblé (ce que reçoit la page) ─────────────────────
const assembled = computed(() => {
  const objet = blocks.objet.trim().replace(/^objet\s*:\s*/i, "");
  const paragraphs = [
    support.value === "courriel" && objet ? `Objet : ${objet}` : "",
    blocks.salutation,
    blocks.intro,
    blocks.body,
    blocks.request,
  ]
    .map((s) => s.trim())
    .filter(Boolean);
  const ending = [blocks.closing, blocks.signature]
    .map((s) => s.trim())
    .filter(Boolean)
    .join("\n");
  return [...paragraphs, ending].filter(Boolean).join("\n\n");
});

watch(assembled, (text) => {
  if (mode.value !== "exam") model.value = text;
});

onMounted(() => {
  loadMode();
  // Un texte déjà présent (reprise) est placé dans le corps du message
  if (mode.value !== "exam" && model.value.trim()) blocks.body = model.value;
});

function setMode(next: "guided" | "autonomous" | "exam") {
  saveMode(next);
}

// Retour de la page blanche vers les blocs : le texte libre va dans le corps.
// Surveillé ici car le mode peut aussi changer depuis une autre tâche.
watch(mode, (next, prev) => {
  if (prev === "exam" && next !== "exam" && model.value.trim() && model.value !== assembled.value) {
    for (const key of Object.keys(blocks) as (keyof typeof blocks)[]) blocks[key] = "";
    blocks.body = model.value;
  }
});

// ── Aides ─────────────────────────────────────────────────────
function formulas(key: string): string[] {
  return FORMULAS[key]?.[register.value] ?? [];
}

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
    model.value =
      model.value.slice(0, pos) +
      ch +
      model.value.slice(el?.selectionEnd ?? pos);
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

// ── Compteur et registre ──────────────────────────────────────
function countWords(text: string): number {
  return text.trim() ? text.trim().split(/\s+/).length : 0;
}

const total = computed(() => countWords(model.value));

const wordClass = computed(() => {
  if (total.value < props.wordMin) return "text-red-500";
  if (total.value > props.wordMax) return "text-amber-500";
  return "text-emerald-600 dark:text-emerald-400";
});

const registerWarning = computed(() => {
  const text = ` ${model.value.toLowerCase()} `;
  const usesTu =
    /[\s,.;:!?«(](tu|te|toi|ton|ta|tes)[\s,.;:!?»)]/.test(text) ||
    /[\s«(]t['’]/.test(text);
  const usesVous = /[\s,.;:!?«(](vous|votre|vos)[\s,.;:!?»)]/.test(text);
  if (usesTu && usesVous)
    return "Vous mélangez « tu » et « vous » : vérifiez le registre.";
  if (mode.value !== "exam" && register.value === "vous" && usesTu)
    return "Vous avez choisi « vous », mais le texte tutoie.";
  if (mode.value !== "exam" && register.value === "tu" && usesVous && !usesTu) {
    return "Vous avez choisi « tu », mais le texte vouvoie.";
  }
  return "";
});

// ── Lecture de la consigne ────────────────────────────────────
function detectSupport(instruction: string): string {
  const s = instruction.toLowerCase();
  if (/courriel|e-mail|email|\bmail\b/.test(s)) return "courriel";
  if (/(écrivez|rédigez|publiez) une annonce/.test(s)) return "annonce";
  return "message";
}

function detectRegister(instruction: string): "tu" | "vous" {
  const s = instruction.toLowerCase();
  // Le destinataire suit en général « écrivez… à / au / aux »
  const match = s.match(/(?:écrivez|rédigez|envoyez|laissez|répondez)[^.]*?\b(?:à|au|aux)\s+([^.,;:!?]+)/);
  const target = match?.[1] ?? s;
  const formal = /cette personne|propriétaire|directeur|directrice|service|professeur|responsable|agence|entreprise|mairie|client|voisin|inconnu|madame|monsieur/;
  // Plusieurs destinataires : « vous » même entre proches
  const plural = /\b(vos|tes|des|les)\s|\bamis\b|amies|collègues|membres|groupe|tout le monde|famille/;
  const familiar = /\bami|amie|copain|copine|cousin|frère|sœur|soeur|parents|collègue|camarade/;
  if (formal.test(target)) return "vous";
  if (plural.test(target)) return "vous";
  if (familiar.test(target)) return "tu";
  return "vous";
}
</script>

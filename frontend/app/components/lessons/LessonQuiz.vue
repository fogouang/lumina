<template>
  <section class="rounded-card border border-line bg-card p-5 shadow-soft">
    <div class="mb-4 flex items-center justify-between gap-3">
      <h3 class="font-heading text-sm font-bold uppercase tracking-wider text-primary">Entraînez-vous</h3>
      <span v-if="!finished" class="font-mono text-xs tabular-nums text-muted">
        {{ index + 1 }} / {{ exercises.length }}
      </span>
    </div>

    <!-- Question en cours -->
    <template v-if="!finished && current">
      <p class="mb-4 text-[0.9375rem] font-semibold leading-relaxed text-ink">{{ current.question }}</p>

      <div class="flex flex-col gap-2">
        <button
          v-for="(option, i) in current.options"
          :key="i"
          type="button"
          :disabled="selected !== null"
          class="flex items-center justify-between gap-3 rounded-xl border px-4 py-3 text-left text-sm font-semibold transition-colors"
          :class="optionClass(i)"
          @click="choose(i)"
        >
          {{ option }}
          <i v-if="selected !== null && i === current.answer" class="pi pi-check text-xs" />
          <i v-else-if="selected === i" class="pi pi-times text-xs" />
        </button>
      </div>

      <div
        v-if="selected !== null"
        class="mt-4 rounded-2xl p-3.5 text-sm leading-relaxed"
        :class="
          selected === current.answer
            ? 'bg-emerald-50 text-emerald-800 dark:bg-emerald-500/10 dark:text-emerald-300'
            : 'bg-red-50 text-red-800 dark:bg-red-500/10 dark:text-red-300'
        "
      >
        <strong>{{ selected === current.answer ? "Bonne réponse." : "Pas tout à fait." }}</strong>
        {{ current.explanation }}
      </div>

      <div class="mt-4 flex justify-end">
        <AppButton
          :label="index < exercises.length - 1 ? 'Question suivante' : 'Voir mon score'"
          icon="pi pi-arrow-right"
          icon-pos="right"
          variant="gradient"
          :disabled="selected === null"
          @click="next"
        />
      </div>
    </template>

    <!-- Score -->
    <div v-else class="flex flex-col items-center gap-3 py-4 text-center">
      <p class="font-heading text-5xl font-extrabold tabular-nums" :class="passed ? 'text-emerald-600 dark:text-emerald-400' : 'text-ink'">
        {{ score }}<span class="text-2xl text-faint">/{{ exercises.length }}</span>
      </p>
      <p class="max-w-sm text-sm leading-relaxed text-muted">
        <template v-if="passed">Notion maîtrisée. Vous ferez moins cette faute dans vos prochaines copies.</template>
        <template v-else>Relisez la règle et le piège, puis réessayez : 4 bonnes réponses sur 5 valident la notion.</template>
      </p>
      <AppButton label="Recommencer" icon="pi pi-refresh" variant="secondary" :loading="saving" @click="restart" />
    </div>
  </section>
</template>

<script setup lang="ts">
import type { LessonExercise } from "#shared/api/models/LessonExercise";

const props = defineProps<{
  notion: string;
  exercises: LessonExercise[];
}>();

const emit = defineEmits<{ saved: [score: number] }>();

const { post } = useApi();

const index = ref(0);
const choices = ref<(number | null)[]>(props.exercises.map(() => null));
const finished = ref(false);
const saving = ref(false);

const current = computed(() => props.exercises[index.value]);
const selected = computed(() => choices.value[index.value] ?? null);
const score = computed(() => choices.value.filter((c, i) => c === props.exercises[i]?.answer).length);
const passed = computed(() => score.value >= Math.ceil(props.exercises.length * 0.8));

function choose(i: number) {
  if (selected.value !== null) return;
  choices.value[index.value] = i;
}

function optionClass(i: number): string {
  if (selected.value === null) return "border-line bg-card text-ink hover:border-primary/40 hover:bg-primary/5";
  if (i === current.value?.answer) {
    return "border-emerald-300 bg-emerald-50 text-emerald-800 dark:border-emerald-500/40 dark:bg-emerald-500/10 dark:text-emerald-300";
  }
  if (i === selected.value) {
    return "border-red-300 bg-red-50 text-red-800 dark:border-red-500/40 dark:bg-red-500/10 dark:text-red-300";
  }
  return "border-line bg-card text-faint";
}

async function next() {
  if (index.value < props.exercises.length - 1) {
    index.value++;
    return;
  }
  finished.value = true;
  saving.value = true;
  try {
    await post(`/v1/lessons/${props.notion}/result`, { score: score.value, total: props.exercises.length });
    emit("saved", score.value);
  } catch {
    /* le score reste affiché même si l'enregistrement échoue */
  } finally {
    saving.value = false;
  }
}

function restart() {
  index.value = 0;
  choices.value = props.exercises.map(() => null);
  finished.value = false;
}
</script>
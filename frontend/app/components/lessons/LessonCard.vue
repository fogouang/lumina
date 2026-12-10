<template>
  <NuxtLink
    :to="`/mon-compte/remise-a-niveau/${lesson.notion}`"
    class="group flex items-start gap-3 rounded-2xl border border-line bg-card p-4 transition-all duration-200 hover:-translate-y-0.5 hover:border-primary/30 hover:shadow-lift"
  >
    <span
      class="grid size-10 shrink-0 place-items-center rounded-leaf"
      :class="
        lesson.completed
          ? 'bg-emerald-100 text-emerald-600 dark:bg-emerald-500/15 dark:text-emerald-300'
          : lesson.locked
            ? 'bg-card-2 text-faint'
            : 'bg-primary/10 text-primary'
      "
    >
      <i :class="lesson.completed ? 'pi pi-check' : lesson.locked ? 'pi pi-lock' : 'pi pi-book'" />
    </span>
    <div class="min-w-0 flex-1">
      <p class="text-sm font-semibold leading-snug text-ink group-hover:text-primary">{{ lesson.title }}</p>
      <p class="mt-1 flex flex-wrap items-center gap-2 text-xs text-muted">
        <span class="inline-flex items-center gap-1"><i class="pi pi-clock text-[0.65rem]" /> {{ lesson.duration_minutes }} min</span>
        <span v-if="lesson.best_score != null" class="font-semibold tabular-nums text-ink">
          Meilleur score : {{ lesson.best_score }}/{{ lesson.total }}
        </span>
        <span
          v-if="lesson.free_preview && showFreeBadge"
          class="rounded-full bg-accent-100 px-2 py-0.5 text-[0.65rem] font-bold text-accent-800 dark:bg-accent-500/15 dark:text-accent-300"
        >
          Essai gratuit
        </span>
      </p>
    </div>
  </NuxtLink>
</template>

<script setup lang="ts">
import type { LessonSummary } from "#shared/api/models/LessonSummary";

defineProps<{
  lesson: LessonSummary;
  showFreeBadge?: boolean;
}>();
</script>
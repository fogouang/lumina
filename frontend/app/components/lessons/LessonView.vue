<template>
  <div class="flex flex-col gap-5">
    <!-- La règle -->
    <section>
      <h3 class="mb-2 font-heading text-sm font-bold uppercase tracking-wider text-primary">La règle</h3>
      <ul class="flex flex-col gap-2">
        <li v-for="(line, i) in lesson.rule" :key="i" class="flex items-start gap-2.5 text-[0.9375rem] leading-relaxed text-ink">
          <span class="mt-2 size-1.5 shrink-0 rounded-full bg-primary" />
          {{ line }}
        </li>
      </ul>
    </section>

    <!-- Exemples -->
    <section>
      <h3 class="mb-2 font-heading text-sm font-bold uppercase tracking-wider text-primary">Exemples</h3>
      <div class="flex flex-col gap-2.5">
        <div v-for="(ex, i) in lesson.examples" :key="i" class="rounded-2xl border border-line bg-card p-3.5">
          <p class="flex items-start gap-2 text-sm text-red-600 dark:text-red-400">
            <i class="pi pi-times mt-1 text-[0.65rem]" /><span class="line-through decoration-red-400">{{ ex.wrong }}</span>
          </p>
          <p class="mt-1 flex items-start gap-2 text-sm font-semibold text-emerald-700 dark:text-emerald-400">
            <i class="pi pi-check mt-1 text-[0.65rem]" />{{ ex.right }}
          </p>
          <p v-if="ex.why" class="mt-1.5 text-xs leading-relaxed text-muted">{{ ex.why }}</p>
        </div>
      </div>
    </section>

    <!-- Piège et astuce -->
    <div v-if="lesson.trap" class="flex items-start gap-3 rounded-2xl border border-accent-200 bg-accent-50 p-4 dark:border-accent-500/25 dark:bg-accent-500/10">
      <i class="pi pi-exclamation-triangle mt-0.5 text-accent-700 dark:text-accent-300" />
      <p class="text-sm leading-relaxed text-ink"><strong>Le piège :</strong> {{ lesson.trap }}</p>
    </div>
    <div v-if="lesson.tip" class="flex items-start gap-3 rounded-2xl border border-primary/20 bg-primary/5 p-4">
      <i class="pi pi-lightbulb mt-0.5 text-primary" />
      <p class="text-sm leading-relaxed text-ink"><strong>L'astuce :</strong> {{ lesson.tip }}</p>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { LessonDetail } from "#shared/api/models/LessonDetail";

defineProps<{ lesson: LessonDetail }>();
</script>
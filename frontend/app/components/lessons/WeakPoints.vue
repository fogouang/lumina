<template>
  <section class="rounded-card border border-primary/20 bg-primary/5 p-5">
    <h2 class="mb-1 flex items-center gap-2 font-heading text-base font-bold text-ink">
      <i class="pi pi-bullseye text-primary" /> Vos points faibles
    </h2>
    <p class="mb-4 text-sm text-muted">Les notions où vous faites le plus de fautes dans vos expressions écrites.</p>

    <ol class="flex flex-col gap-2">
      <li
        v-for="(point, i) in points"
        :key="point.notion"
        class="flex flex-wrap items-center gap-3 rounded-2xl border border-line bg-card p-3.5"
      >
        <span class="grid size-8 shrink-0 place-items-center rounded-full brand-gradient text-xs font-bold text-white">
          {{ i + 1 }}
        </span>
        <div class="min-w-0 flex-1">
          <p class="text-sm font-semibold text-ink">{{ point.title }}</p>
          <p class="text-xs text-muted">{{ point.error_count }} faute{{ point.error_count > 1 ? "s" : "" }} dans vos corrections</p>
        </div>
        <AppCta
          v-if="point.available && !point.locked"
          :to="`/mon-compte/remise-a-niveau/${point.notion}`"
          label="Travailler"
          icon="pi pi-arrow-right"
          size="md"
        />
        <span v-else-if="point.locked" class="inline-flex items-center gap-1.5 text-xs font-semibold text-muted">
          <i class="pi pi-lock text-[0.65rem]" /> Réservé aux abonnés
        </span>
        <span v-else class="text-xs text-faint">Leçon bientôt disponible</span>
      </li>
    </ol>
  </section>
</template>

<script setup lang="ts">
import type { WeakPoint } from "#shared/api/models/WeakPoint";

defineProps<{ points: WeakPoint[] }>();
</script>
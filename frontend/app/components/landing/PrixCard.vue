<script setup lang="ts">
// Une formule de la grille tarifaire. Le bouton est passé par le slot « cta ».
defineProps<{
  name: string;
  price: string;
  unit?: string;
  note: string;
  features: string[];
  badge?: string;
  featured?: boolean;
}>();
</script>

<template>
  <article
    class="flex h-full flex-col rounded-[2rem_0.5rem] p-8"
    :class="featured ? 'featured-panel text-white shadow-brand lg:-my-4 lg:py-12' : 'border border-line bg-card shadow-soft'"
  >
    <div class="flex items-center justify-between gap-3">
      <h3 class="font-heading text-lg font-bold" :class="featured ? 'text-white' : 'text-ink'">{{ name }}</h3>
      <span
        v-if="badge"
        class="rounded-full bg-accent-400 px-3 py-1 text-xs font-bold uppercase tracking-wide text-accent-950 shadow-soft"
      >
        {{ badge }}
      </span>
    </div>

    <p class="mt-4 flex items-baseline gap-2">
      <span class="font-heading text-4xl font-extrabold" :class="featured ? 'text-white' : 'text-ink'">{{ price }}</span>
      <span v-if="unit" class="text-sm" :class="featured ? 'text-white/75' : 'text-muted'">{{ unit }}</span>
    </p>
    <p class="mt-2 text-sm" :class="featured ? 'font-semibold text-accent-400' : 'text-muted'">{{ note }}</p>

    <ul class="mt-7 flex flex-1 flex-col gap-3">
      <li v-for="feature in features" :key="feature" class="flex gap-2.5 text-sm">
        <i class="pi pi-check mt-0.5" :class="featured ? 'text-accent-400' : 'text-primary'" />
        <span :class="featured ? 'text-white/90' : 'text-ink'">{{ feature }}</span>
      </li>
    </ul>

    <div class="mt-8">
      <slot name="cta" />
    </div>
  </article>
</template>
<template>
  <details v-if="items.length" class="group mb-8 rounded-card border border-line bg-card shadow-soft lg:hidden">
    <summary class="flex cursor-pointer list-none items-center justify-between gap-3 px-4 py-3.5">
      <span class="flex items-center gap-2 text-sm font-bold text-ink">
        <i class="pi pi-list text-primary" /> Sommaire
      </span>
      <i class="pi pi-chevron-down text-xs text-muted transition-transform group-open:rotate-180" />
    </summary>
    <ol class="flex flex-col gap-1 border-t border-line px-4 py-3">
      <li v-for="(item, i) in items" :key="item.id">
        <a :href="`#${item.id}`" class="flex gap-2 py-1 text-sm leading-snug text-muted hover:text-primary">
          <span class="font-mono text-xs text-faint">{{ i + 1 }}.</span>
          {{ item.text }}
        </a>
      </li>
    </ol>
  </details>
</template>

<script setup lang="ts">
defineProps<{ items: { id: string; text: string }[] }>();
</script>
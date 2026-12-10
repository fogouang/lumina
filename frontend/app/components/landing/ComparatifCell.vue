<script setup lang="ts">
// Une cellule du comparatif : true = coche, false = croix, texte = précision
defineProps<{ value: boolean | string; highlight?: boolean }>();
</script>

<template>
  <td class="px-3 py-4 sm:px-5 text-center" :class="highlight ? 'bg-primary-50/60 dark:bg-primary-950/40' : ''">
    <template v-if="value === true">
      <i class="pi pi-check-circle text-lg text-green-600 dark:text-green-400" />
      <span class="sr-only">Oui</span>
    </template>
    <template v-else-if="value === false">
      <i class="pi pi-times-circle text-lg text-red-500" />
      <span class="sr-only">Non</span>
    </template>
    <span v-else class="font-medium" :class="highlight ? 'text-primary-800 dark:text-primary-200' : 'text-muted'">
      {{ value }}
    </span>
  </td>
</template>
<template>
  <span class="font-mono text-xs tabular-nums" :class="tone">{{ length }}<template v-if="max"> / {{ max }}</template></span>
</template>

<script setup lang="ts">
const props = defineProps<{ value: string | null | undefined; min?: number; max?: number }>();

const length = computed(() => (props.value ?? "").length);
const tone = computed(() => {
  if (props.max && length.value > props.max) return "text-red-600 dark:text-red-400";
  if (props.min && length.value < props.min) return "text-amber-600 dark:text-amber-400";
  return "text-emerald-600 dark:text-emerald-400";
});
</script>
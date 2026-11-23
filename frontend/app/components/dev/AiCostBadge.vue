<template>
  <div
    class="fixed bottom-4 right-4 z-50 w-64 rounded-2xl border border-line bg-card/95 p-3.5 text-xs shadow-lift backdrop-blur"
    role="status"
    aria-label="Coût de la correction IA"
  >
    <div class="mb-2 flex items-center justify-between gap-2">
      <p class="flex items-center gap-1.5 font-heading font-bold text-ink">
        <i class="pi pi-wrench text-[0.65rem] text-primary" /> Coût de la correction
      </p>
      <button
        type="button"
        aria-label="Masquer"
        class="grid size-6 place-items-center rounded-lg text-faint hover:bg-card-2 hover:text-ink"
        @click="hidden = true"
      >
        <i class="pi pi-times text-[0.6rem]" />
      </button>
    </div>

    <dl class="grid grid-cols-2 gap-x-3 gap-y-1.5">
      <dt class="text-muted">Entrée</dt>
      <dd class="text-right font-mono tabular-nums text-ink">{{ format(usage.input_tokens) }} jetons</dd>
      <dt class="text-muted">Sortie</dt>
      <dd class="text-right font-mono tabular-nums text-ink">{{ format(usage.output_tokens) }} jetons</dd>
      <dt class="text-muted">Durée</dt>
      <dd class="text-right font-mono tabular-nums text-ink">{{ usage.duration_seconds ?? 0 }} s</dd>
      <dt class="text-muted">Coût</dt>
      <dd class="text-right font-mono font-bold tabular-nums text-ink">
        {{ (usage.cost_usd ?? 0).toFixed(4) }} $
      </dd>
      <dt class="text-muted">≈ FCFA</dt>
      <dd class="text-right font-mono font-bold tabular-nums text-primary">
        {{ Math.round((usage.cost_usd ?? 0) * FCFA_PER_USD) }} FCFA
      </dd>
    </dl>

    <p class="mt-2 truncate text-[0.65rem] text-faint">{{ usage.model }}</p>
  </div>
</template>

<script setup lang="ts">
import type { EEUsage } from "#shared/api/models/EEUsage";

defineProps<{ usage: EEUsage }>();

// Taux indicatif, à ajuster si besoin
const FCFA_PER_USD = 600;

const hidden = defineModel<boolean>("hidden", { default: false });

function format(n: number | undefined): string {
  return (n ?? 0).toLocaleString("fr-FR");
}
</script>
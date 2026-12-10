<template>
  <div class="flex flex-col gap-5">
    <NuxtLink
      to="/mon-compte/tentatives"
      class="inline-flex w-fit items-center gap-2 text-sm font-medium text-muted transition-colors hover:text-primary"
    >
      <i class="pi pi-arrow-left text-xs" />
      Retour à mes tentatives
    </NuxtLink>

    <!-- Chargement -->
    <div v-if="loading" class="flex flex-col gap-4">
      <Skeleton height="10rem" border-radius="1.25rem" />
      <Skeleton height="20rem" border-radius="1.25rem" />
    </div>

    <!-- Introuvable -->
    <div
      v-else-if="!detail"
      class="flex flex-col items-center gap-3 rounded-card border border-line bg-card px-6 py-14 text-center shadow-soft"
    >
      <span class="grid size-14 place-items-center rounded-leaf bg-card-2 text-faint">
        <i class="pi pi-file-excel text-2xl" />
      </span>
      <p class="font-semibold text-ink">Copie introuvable.</p>
    </div>

    <template v-else>
      <div>
        <h1 class="account-page-title mb-1">
          Expression écrite · {{ detail.source === "series" ? `Série ${detail.series_number ?? "-"}` : "Simulateur" }}
        </h1>
        <p class="text-sm text-muted">Copie du {{ formatDate(detail.created_at) }}</p>
      </div>

      <!-- En attente de correction -->
      <div
        v-if="!detail.correction"
        class="flex items-start gap-3 rounded-2xl border border-accent-200 bg-accent-50 p-5 dark:border-accent-500/25 dark:bg-accent-500/10"
      >
        <i class="pi pi-clock mt-0.5 text-accent-700 dark:text-accent-300" />
        <p class="text-sm leading-relaxed text-ink">
          Cette copie a bien été enregistrée, mais elle n'a pas encore été corrigée. Sa correction apparaîtra ici dès qu'elle sera prête.
        </p>
      </div>

      <CorrectionResult
        v-else
        :correction="detail.correction"
        :texts="detail.texts"
        :subjects="detail.subjects"
        :documents="detail.documents"
      />
    </template>
  </div>
</template>

<script setup lang="ts">
import type { EEHistoryDetail } from "#shared/api/models/EEHistoryDetail";
import type { SuccessResponse_EEHistoryDetail_ } from "#shared/api/models/SuccessResponse_EEHistoryDetail_";
import CorrectionResult from "~/components/ee/CorrectionResult.vue";
import { site } from "~/config/site";

definePageMeta({ layout: "account", middleware: "auth" });

const route = useRoute();
const { get } = useApi();

const loading = ref(true);
const detail = ref<EEHistoryDetail | null>(null);

onMounted(async () => {
  try {
    const res = await get<SuccessResponse_EEHistoryDetail_>(
      `/v1/public-expressions/ee/history/${route.params.source}/${route.params.id}`,
    );
    detail.value = res.data ?? null;
  } catch {
    detail.value = null;
  } finally {
    loading.value = false;
  }
});

function formatDate(iso: string): string {
  return new Date(iso).toLocaleDateString("fr-FR", {
    day: "2-digit",
    month: "long",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  });
}

useHead({ title: `Ma correction d'expression écrite | ${site.name}` });
</script>
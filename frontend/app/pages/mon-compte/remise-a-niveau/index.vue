<template>
  <div class="flex flex-col gap-6">
    <div>
      <h1 class="account-page-title mb-1">Remise à niveau</h1>
      <p class="text-sm text-muted">
        Des fiches courtes pour corriger les fautes qui coûtent le plus de points à l'écrit du TCF Canada.
      </p>
    </div>

    <div v-if="loading" class="flex flex-col gap-4">
      <Skeleton height="10rem" border-radius="1.25rem" />
      <Skeleton height="14rem" border-radius="1.25rem" />
    </div>

    <template v-else-if="catalog">
      <WeakPoints v-if="catalog.weak_points.length" :points="catalog.weak_points" />

      <div
        v-if="!catalog.has_full_access"
        class="flex flex-col gap-3 rounded-2xl border border-accent-200 bg-accent-50 p-4 sm:flex-row sm:items-center dark:border-accent-500/25 dark:bg-accent-500/10"
      >
        <i class="pi pi-gift shrink-0 text-accent-700 dark:text-accent-300" />
        <p class="flex-1 text-sm leading-relaxed text-ink">
          Votre essai donne accès aux leçons marquées <strong>Essai gratuit</strong>. Abonnez-vous pour débloquer toute la remise à niveau.
        </p>
        <AppCta to="/tarifs" label="Voir les offres" icon="pi pi-crown" size="md" class="shrink-0" />
      </div>

      <section v-for="family in catalog.families" :key="family.key" class="account-section">
        <h2 class="account-section__title">{{ family.label }}</h2>
        <div class="grid grid-cols-1 gap-3 sm:grid-cols-2 xl:grid-cols-3">
          <LessonCard
            v-for="lesson in family.lessons"
            :key="lesson.notion"
            :lesson="lesson"
            :show-free-badge="!catalog.has_full_access"
          />
        </div>
      </section>
    </template>

    <p v-else class="text-sm text-muted">Impossible de charger la remise à niveau.</p>
  </div>
</template>

<script setup lang="ts">
import type { LessonCatalog } from "#shared/api/models/LessonCatalog";
import type { SuccessResponse_LessonCatalog_ } from "#shared/api/models/SuccessResponse_LessonCatalog_";
import LessonCard from "~/components/lessons/LessonCard.vue";
import WeakPoints from "~/components/lessons/WeakPoints.vue";
import { site } from "~/config/site";

definePageMeta({ layout: "account", middleware: "auth" });

const { get } = useApi();

const loading = ref(true);
const catalog = ref<LessonCatalog | null>(null);

onMounted(async () => {
  try {
    const res = await get<SuccessResponse_LessonCatalog_>("/v1/lessons");
    catalog.value = res.data ?? null;
  } catch {
    catalog.value = null;
  } finally {
    loading.value = false;
  }
});

useHead({ title: `Remise à niveau | ${site.name}` });
</script>
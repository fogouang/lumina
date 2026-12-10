<template>
  <div class="flex flex-col gap-5">
    <NuxtLink
      to="/mon-compte/remise-a-niveau"
      class="inline-flex w-fit items-center gap-2 text-sm font-medium text-muted transition-colors hover:text-primary"
    >
      <i class="pi pi-arrow-left text-xs" />
      Toutes les leçons
    </NuxtLink>

    <div v-if="loading" class="flex flex-col gap-4">
      <Skeleton height="12rem" border-radius="1.25rem" />
      <Skeleton height="16rem" border-radius="1.25rem" />
    </div>

    <LessonLocked v-else-if="locked" />

    <p v-else-if="!lesson" class="text-sm text-muted">Cette leçon n'existe pas ou n'est pas encore disponible.</p>

    <template v-else>
      <div>
        <h1 class="account-page-title mb-1">{{ lesson.title }}</h1>
        <p class="flex flex-wrap items-center gap-3 text-sm text-muted">
          <span class="inline-flex items-center gap-1"><i class="pi pi-clock text-xs" /> {{ lesson.duration_minutes }} min</span>
          <span v-if="bestScore != null" class="font-semibold text-ink">
            Meilleur score : {{ bestScore }}/{{ lesson.exercises.length }}
          </span>
        </p>
      </div>

      <section class="account-section">
        <LessonView :lesson="lesson" />
      </section>

      <LessonQuiz :notion="lesson.notion" :exercises="lesson.exercises" @saved="onSaved" />
    </template>
  </div>
</template>

<script setup lang="ts">
import type { LessonDetail } from "#shared/api/models/LessonDetail";
import type { SuccessResponse_LessonDetail_ } from "#shared/api/models/SuccessResponse_LessonDetail_";
import LessonLocked from "~/components/lessons/LessonLocked.vue";
import LessonQuiz from "~/components/lessons/LessonQuiz.vue";
import LessonView from "~/components/lessons/LessonView.vue";
import { site } from "~/config/site";

definePageMeta({ layout: "account", middleware: "auth" });

const route = useRoute();
const { get } = useApi();

const loading = ref(true);
const locked = ref(false);
const lesson = ref<LessonDetail | null>(null);
const bestScore = ref<number | null>(null);

onMounted(async () => {
  try {
    const res = await get<SuccessResponse_LessonDetail_>(`/v1/lessons/${route.params.notion}`);
    lesson.value = res.data ?? null;
    bestScore.value = lesson.value?.best_score ?? null;
  } catch (err: any) {
    const message = String(err?.data?.message ?? err?.data?.detail ?? "");
    locked.value = message.includes("réservée aux abonnés");
  } finally {
    loading.value = false;
  }
});

function onSaved(score: number) {
  bestScore.value = Math.max(bestScore.value ?? 0, score);
}

useHead({ title: computed(() => `${lesson.value?.title ?? "Leçon"} | ${site.name}`) });
</script>
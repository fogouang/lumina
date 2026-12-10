<template>
  <Drawer
    v-model:visible="visible"
    position="right"
    class="w-full sm:w-136"
    :pt="{ header: { class: 'hidden' }, content: { class: 'p-0' } }"
  >
    <div class="flex h-full flex-col">
      <div class="flex items-center justify-between gap-3 border-b border-line px-5 py-3.5">
        <p class="font-heading text-sm font-bold text-ink">{{ lesson?.title ?? "Remise à niveau" }}</p>
        <button
          type="button"
          aria-label="Fermer"
          class="grid size-8 place-items-center rounded-lg text-muted hover:bg-card-2 hover:text-ink"
          @click="visible = false"
        >
          <i class="pi pi-times text-xs" />
        </button>
      </div>

      <div class="flex-1 overflow-y-auto p-5">
        <div v-if="loading" class="flex flex-col gap-3">
          <Skeleton height="8rem" border-radius="1rem" />
          <Skeleton height="12rem" border-radius="1rem" />
        </div>
        <LessonLocked v-else-if="locked" />
        <p v-else-if="!lesson" class="text-sm text-muted">Cette leçon n'est pas encore disponible.</p>
        <div v-else class="flex flex-col gap-5">
          <LessonView :lesson="lesson" />
          <LessonQuiz :key="lesson.notion" :notion="lesson.notion" :exercises="lesson.exercises" />
        </div>
      </div>
    </div>
  </Drawer>
</template>

<script setup lang="ts">
import type { LessonDetail } from "#shared/api/models/LessonDetail";
import type { SuccessResponse_LessonDetail_ } from "#shared/api/models/SuccessResponse_LessonDetail_";
import LessonLocked from "~/components/lessons/LessonLocked.vue";
import LessonQuiz from "~/components/lessons/LessonQuiz.vue";
import LessonView from "~/components/lessons/LessonView.vue";

// Identifiant de la notion à ouvrir ; null = panneau fermé
const notion = defineModel<string | null>("notion", { default: null });

const { get } = useApi();

const loading = ref(false);
const locked = ref(false);
const lesson = ref<LessonDetail | null>(null);

const visible = computed({
  get: () => notion.value !== null,
  set: (open: boolean) => {
    if (!open) notion.value = null;
  },
});

watch(notion, async (value) => {
  if (!value) return;
  loading.value = true;
  locked.value = false;
  lesson.value = null;
  try {
    const res = await get<SuccessResponse_LessonDetail_>(`/v1/lessons/${value}`);
    lesson.value = res.data ?? null;
  } catch (err: any) {
    const message = String(err?.data?.message ?? err?.data?.detail ?? "");
    locked.value = message.includes("réservée aux abonnés");
  } finally {
    loading.value = false;
  }
});
</script>
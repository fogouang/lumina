<template>
  <div class="min-h-screen bg-canvas">
    <!-- Chargement -->
    <div
      v-if="loading"
      class="flex min-h-screen flex-col items-center justify-center gap-3"
    >
      <i class="pi pi-spin pi-spinner text-3xl text-primary" />
      <p class="text-sm text-muted">Préparation du module...</p>
    </div>

    <!-- Erreur -->
    <div
      v-else-if="error"
      class="flex min-h-screen items-center justify-center p-4"
    >
      <div
        class="flex max-w-md flex-col items-center gap-4 rounded-card border border-line bg-card p-8 text-center shadow-lift"
      >
        <span
          class="grid size-14 place-items-center rounded-full bg-red-100 text-red-600 dark:bg-red-950 dark:text-red-400"
        >
          <i class="pi pi-exclamation-triangle text-xl" />
        </span>
        <p class="text-muted">{{ error }}</p>
        <AppCta
          :to="`/epreuve/${slug}/series/${seriesId}`"
          label="Retour"
          icon="pi pi-arrow-left"
          icon-pos="left"
          variant="outline"
          size="md"
        />
      </div>
    </div>

    <!-- Le module ne démarre qu'une fois le choix fait (reprise ou nouveau départ) -->
    <template v-else-if="ready">
      <!-- CO -->
      <ExamStepComprehension
        v-if="moduleKey === 'co' && attemptId && oralQuestions.length"
        :questions="oralQuestions"
        :all-oral-questions="oralQuestions"
        :all-written-questions="writtenQuestions"
        :attempt-id="attemptId"
        :total-seconds="35 * 60"
        :is-step-c-o="true"
        :model-value="answers"
        @update:model-value="answers = $event"
        @next-step="onDone"
        @quit="onQuit"
      />

      <!-- CE -->
      <ExamStepComprehension
        v-else-if="moduleKey === 'ce' && attemptId && writtenQuestions.length"
        :questions="writtenQuestions"
        :all-oral-questions="oralQuestions"
        :all-written-questions="writtenQuestions"
        :attempt-id="attemptId"
        :total-seconds="60 * 60"
        :is-step-c-o="false"
        :model-value="answers"
        @update:model-value="answers = $event"
        @next-step="onDone"
        @quit="onQuit"
      />

      <!-- EE -->
      <ExamStepExpressionEcrite
        v-else-if="moduleKey === 'ee' && attemptId"
        :tasks="writtenTasks"
        :attempt-id="attemptId"
        :ai-credits="aiCredits"
        @next-step="onDone"
        @quit="onQuit"
      />

      <!-- EO -->
      <ExamStepExpressionOrale
        v-else-if="moduleKey === 'eo'"
        :tasks="oralTasks"
        @finish="confirmFinish = true"
        @quit="onQuit"
      />
    </template>

    <!-- Reprendre ou recommencer -->
    <Dialog
      v-model:visible="resumeDialog"
      modal
      :closable="false"
      :draggable="false"
      :style="{ width: '28rem' }"
      :breakpoints="{ '640px': '94vw' }"
      :pt="{ mask: { class: 'backdrop-blur-sm' } }"
    >
      <template #header>
        <div class="flex items-center gap-3">
          <span
            class="grid size-10 place-items-center rounded-xl bg-primary/10 text-primary"
          >
            <i class="pi pi-history" />
          </span>
          <h3 class="font-heading text-lg font-bold text-ink">
            Module déjà commencé
          </h3>
        </div>
      </template>
      <p class="leading-relaxed text-muted">
        Vous avez commencé ce module avec
        <strong class="text-ink"
          >{{ resumeCount }} réponse{{ resumeCount > 1 ? "s" : "" }}
          enregistrée{{ resumeCount > 1 ? "s" : "" }}</strong
        >. Voulez-vous reprendre là où vous en étiez, ou recommencer à zéro ?
      </p>
      <template #footer>
        <AppButton
          label="Recommencer à zéro"
          icon="pi pi-refresh"
          variant="ghost"
          :loading="restarting"
          @click="restartAttempt"
        />
        <AppButton
          label="Reprendre"
          icon="pi pi-play"
          variant="gradient"
          :disabled="restarting"
          @click="resumeAttempt"
        />
      </template>
    </Dialog>

    <!-- Terminer -->
    <Dialog
      v-model:visible="confirmFinish"
      modal
      :draggable="false"
      :closable="!finishing"
      :style="{ width: '28rem' }"
      :breakpoints="{ '640px': '94vw' }"
      :pt="{ mask: { class: 'backdrop-blur-sm' } }"
    >
      <template #header>
        <div class="flex items-center gap-3">
          <span
            class="grid size-10 place-items-center rounded-xl bg-green-100 text-green-600 dark:bg-green-950 dark:text-green-400"
          >
            <i class="pi pi-flag" />
          </span>
          <h3 class="font-heading text-lg font-bold text-ink">
            Module terminé
          </h3>
        </div>
      </template>
      <p class="leading-relaxed text-muted">
        Vous avez terminé ce module. Voulez-vous valider et voir vos résultats ?
      </p>
      <div
        v-if="unansweredInModule > 0"
        class="mt-4 flex items-start gap-3 rounded-2xl border border-accent-200 bg-accent-50 p-3.5 dark:border-accent-900 dark:bg-accent-950"
      >
        <i
          class="pi pi-exclamation-triangle mt-0.5 text-accent-700 dark:text-accent-300"
        />
        <p class="text-sm font-medium text-accent-900 dark:text-accent-200">
          Il vous reste
          <strong
            >{{ unansweredInModule }} question{{
              unansweredInModule > 1 ? "s" : ""
            }}
            sans réponse</strong
          >. Chaque question vide vaut 0 point. Cliquez sur « Continuer » pour y
          répondre.
        </p>
      </div>
      <div
        v-if="syncError"
        class="mt-4 flex items-start gap-3 rounded-2xl border border-red-200 bg-red-50 p-3.5 dark:border-red-900 dark:bg-red-950"
      >
        <i class="pi pi-wifi mt-0.5 text-red-600 dark:text-red-400" />
        <p class="text-sm font-medium text-red-700 dark:text-red-300">
          Connexion au serveur impossible. Vos réponses sont conservées sur cet
          appareil. Vérifiez votre connexion puis cliquez sur « Réessayer ».
        </p>
      </div>
      <p
        v-if="finishing && !syncError"
        class="mt-4 flex items-center gap-2 text-sm text-muted"
      >
        <i class="pi pi-spin pi-spinner text-primary" />
        Enregistrement de vos réponses, merci de patienter...
      </p>
      <template #footer>
        <AppButton
          label="Continuer"
          variant="ghost"
          :disabled="finishing"
          @click="confirmFinish = false"
        />
        <AppButton
          :label="syncError ? 'Réessayer' : 'Terminer'"
          :icon="syncError ? 'pi pi-refresh' : 'pi pi-check'"
          variant="gradient"
          :loading="finishing"
          @click="onFinish"
        />
      </template>
    </Dialog>

    <!-- Quitter -->
    <Dialog
      v-model:visible="confirmQuit"
      modal
      :draggable="false"
      :style="{ width: '26rem' }"
      :breakpoints="{ '640px': '94vw' }"
      :pt="{ mask: { class: 'backdrop-blur-sm' } }"
    >
      <template #header>
        <div class="flex items-center gap-3">
          <span
            class="grid size-10 place-items-center rounded-xl bg-red-100 text-red-600 dark:bg-red-950 dark:text-red-400"
          >
            <i class="pi pi-sign-out" />
          </span>
          <h3 class="font-heading text-lg font-bold text-ink">
            Quitter le module ?
          </h3>
        </div>
      </template>
      <p class="leading-relaxed text-muted">
        Vos réponses sont sauvegardées. Vous pourrez reprendre plus tard.
      </p>
      <template #footer>
        <AppButton
          label="Annuler"
          variant="ghost"
          @click="confirmQuit = false"
        />
        <AppButton
          label="Quitter"
          icon="pi pi-sign-out"
          variant="danger"
          @click="doQuit"
        />
      </template>
    </Dialog>
  </div>
</template>

<script setup lang="ts">
import ExamStepComprehension from "~/components/Exam/steps/ExamStepComprehension.vue";
import ExamStepExpressionEcrite from "~/components/Exam/steps/ExamStepExpressionEcrite.vue";
import ExamStepExpressionOrale from "~/components/Exam/steps/ExamStepExpressionOrale.vue";

import type { QuestionResponse } from "#shared/api/models/QuestionResponse";
import type { ExpressionTaskResponse } from "#shared/api/models/ExpressionTaskResponse";
import type { SuccessResponse_ExamAttemptResponse_ } from "#shared/api/models/SuccessResponse_ExamAttemptResponse_";
import type { SuccessResponse_list_ExamAttemptResponse__ } from "#shared/api/models/SuccessResponse_list_ExamAttemptResponse__";
import type { SuccessResponse_list_QuestionResponse__ } from "#shared/api/models/SuccessResponse_list_QuestionResponse__";
import type { SuccessResponse_list_ExpressionTaskResponse__ } from "#shared/api/models/SuccessResponse_list_ExpressionTaskResponse__";
import { site } from "~/config/site";

definePageMeta({ middleware: "auth", layout: "exam" });

const route = useRoute();
const router = useRouter();
const { get, post } = useApi();
const sub = useSubscriptionStore();
const examAnswers = useExamAnswers();

const slug = route.params.slug as string;
const seriesId = route.params.seriesId as string;
const moduleKey = route.params.moduleKey as string; // 'co' | 'ce' | 'ee' | 'eo'

const loading = ref(true);
const error = ref<string | null>(null);
const finishing = ref(false);
const syncError = ref(false);
const confirmFinish = ref(false);
const confirmQuit = ref(false);

// Reprise d'une tentative en cours : l'élève choisit avant que le module démarre
const ready = ref(false);
const resumeDialog = ref(false);
const restarting = ref(false);

const attemptId = ref<string | null>(null);
const oralQuestions = ref<QuestionResponse[]>([]);
const writtenQuestions = ref<QuestionResponse[]>([]);
const writtenTasks = ref<ExpressionTaskResponse[]>([]);
const oralTasks = ref<ExpressionTaskResponse[]>([]);
const answers = ref<Record<string, string>>({});
const aiCredits = computed(() => sub.aiCreditsRemaining ?? 0);
const moduleStartedAt = ref<number>(Date.now());

const moduleLabels: Record<string, string> = {
  co: "Compréhension Orale",
  ce: "Compréhension Écrite",
  ee: "Expression Écrite",
  eo: "Expression Orale",
};

// Questions du module en cours (pour l'envoi groupé)
const moduleQuestionIds = computed(() => {
  if (moduleKey === "co") return oralQuestions.value.map((q) => q.id);
  if (moduleKey === "ce") return writtenQuestions.value.map((q) => q.id);
  return [];
});

// Questions du module sans réponse (avertissement avant de terminer)
const unansweredInModule = computed(
  () => moduleQuestionIds.value.filter((id) => !answers.value[id]).length,
);

// Réponses déjà données dans ce module (dialog de reprise)
const resumeCount = computed(
  () => moduleQuestionIds.value.filter((id) => answers.value[id]).length,
);

onMounted(async () => {
  try {
    await sub.fetchMySubscriptions();

    // Tentative : nouvelle, ou reprise d'une tentative en cours
    let isResumed = false;
    try {
      const res = await post<SuccessResponse_ExamAttemptResponse_>(
        "/v1/exam-attempts",
        { series_id: seriesId },
      );
      attemptId.value = res.data?.id ?? null;
    } catch {
      const list =
        await get<SuccessResponse_list_ExamAttemptResponse__>(
          "/v1/exam-attempts",
        );
      const ex = (list.data ?? []).find(
        (a) => a.series_id === seriesId && a.status === "in_progress",
      );
      if (ex) {
        attemptId.value = ex.id;
        isResumed = true;
      } else throw new Error("Impossible de démarrer le module.");
    }

    // Questions (seulement si CO ou CE)
    if (moduleKey === "co" || moduleKey === "ce") {
      const qRes = await get<SuccessResponse_list_QuestionResponse__>(
        `/v1/series/${seriesId}/questions`,
      );
      const allQ = (qRes.data ?? []).sort(
        (a, b) => a.question_number - b.question_number,
      );
      oralQuestions.value = allQ.filter((q) => q.type === "oral");
      writtenQuestions.value = allQ.filter((q) => q.type === "written");

      // Reprise : réponses déjà données (serveur + appareil)
      if (attemptId.value) {
        answers.value = await examAnswers.restore(attemptId.value);
      }
    }

    // Tâches (seulement si EE ou EO)
    if (moduleKey === "ee" || moduleKey === "eo") {
      const tRes = await get<SuccessResponse_list_ExpressionTaskResponse__>(
        `/v1/expression-tasks/series/${seriesId}`,
      );
      const allT = tRes.data ?? [];
      writtenTasks.value = allT.filter((t) => t.type === "written");
      oralTasks.value = allT.filter((t) => t.type === "oral");
    }

    // Reprise avec des réponses dans ce module : on demande avant de démarrer
    if (isResumed && resumeCount.value > 0) {
      resumeDialog.value = true;
    } else {
      startModule();
    }
  } catch (err: unknown) {
    error.value = (err as Error)?.message ?? "Une erreur est survenue.";
  } finally {
    loading.value = false;
  }
});

function startModule() {
  moduleStartedAt.value = Date.now();
  ready.value = true;
}

function resumeAttempt() {
  resumeDialog.value = false;
  startModule();
}

async function restartAttempt() {
  if (!attemptId.value) return;
  restarting.value = true;
  try {
    // 1. Abandonner l'ancienne tentative
    await post(`/v1/exam-attempts/${attemptId.value}/abandon`);
    examAnswers.clearLocal(attemptId.value);

    // 2. En créer une nouvelle, vierge
    const res = await post<SuccessResponse_ExamAttemptResponse_>(
      "/v1/exam-attempts",
      { series_id: seriesId },
    );
    attemptId.value = res.data?.id ?? null;
    answers.value = {};

    resumeDialog.value = false;
    startModule();
  } catch {
    resumeDialog.value = false;
    error.value = "Impossible de recommencer le module. Réessayez.";
  } finally {
    restarting.value = false;
  }
}

// Chaque réponse est aussi gardée sur l'appareil
watch(
  answers,
  (val) => {
    if (attemptId.value) examAnswers.saveLocal(attemptId.value, val);
  },
  { deep: true },
);

// Appelé par @next-step des composants CO et CE
function onDone() {
  syncError.value = false;
  confirmFinish.value = true;
}

async function onFinish() {
  if (!attemptId.value) return;
  finishing.value = true;
  syncError.value = false;

  // 1. Envoyer toutes les réponses du module : sans ça, pas de score
  try {
    await examAnswers.syncAll(
      attemptId.value,
      answers.value,
      moduleQuestionIds.value,
    );
  } catch {
    syncError.value = true;
    finishing.value = false;
    return;
  }

  // 2. Calculer le score
  try {
    await post(`/v1/exam-attempts/${attemptId.value}/complete`);
    goToResults();
  } catch (err: any) {
    // Déjà terminée (la réponse précédente s'était perdue) : le score existe, on y va
    const msg = String(err?.data?.message ?? err?.data?.detail ?? "");
    if (msg.includes("déjà terminée")) {
      goToResults();
    } else {
      syncError.value = true;
    }
  } finally {
    finishing.value = false;
  }
}

function goToResults() {
  if (!attemptId.value) return;
  examAnswers.clearLocal(attemptId.value);
  confirmFinish.value = false;
  const elapsed = Math.round((Date.now() - moduleStartedAt.value) / 1000);
  router.push(
    `/epreuve/${slug}/resultats/${attemptId.value}?from=${seriesId}&module=${moduleKey}&elapsed=${elapsed}`,
  );
}

function onQuit() {
  confirmQuit.value = true;
}

function doQuit() {
  confirmQuit.value = false;
  router.push(`/epreuve/${slug}/series/${seriesId}`);
}

useHead({
  title: computed(
    () => `${moduleLabels[moduleKey] ?? "Module"} | ${site.name}`,
  ),
});
</script>
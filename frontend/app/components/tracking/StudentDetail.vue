<template>
  <div>
    <!-- Retour -->
    <NuxtLink
      :to="backLink"
      class="mb-5 inline-flex items-center gap-2 text-sm font-medium text-muted transition-colors hover:text-primary"
    >
      <i class="pi pi-arrow-left text-xs" />
      Retour à la liste
    </NuxtLink>

    <!-- Chargement -->
    <div v-if="loading" class="space-y-4">
      <div class="h-32 animate-pulse rounded-card bg-card" />
      <div class="grid grid-cols-2 gap-4 lg:grid-cols-4">
        <div v-for="n in 4" :key="n" class="h-28 animate-pulse rounded-card bg-card" />
      </div>
      <div class="h-64 animate-pulse rounded-card bg-card" />
    </div>

    <!-- Erreur -->
    <div
      v-else-if="!detail"
      class="flex flex-col items-center rounded-card border border-line bg-card px-6 py-14 text-center shadow-soft"
    >
      <span class="mb-3 grid size-14 place-items-center rounded-leaf bg-card-2 text-faint">
        <i class="pi pi-user-minus text-2xl" />
      </span>
      <p class="text-sm font-medium text-muted">Étudiant introuvable ou non accessible.</p>
    </div>

    <div v-else class="space-y-6">
      <!-- En-tête -->
      <section class="rounded-card border border-line bg-card p-5 shadow-soft sm:p-6">
        <div class="flex flex-col gap-5 lg:flex-row lg:items-center lg:justify-between">
          <div class="flex items-center gap-4">
            <span class="brand-gradient grid size-14 shrink-0 place-items-center rounded-leaf font-heading text-lg font-bold text-white shadow-brand">
              {{ initials(student) }}
            </span>
            <div class="min-w-0">
              <h1 class="truncate font-heading text-xl font-extrabold text-ink sm:text-2xl">
                {{ student.first_name }} {{ student.last_name }}
              </h1>
              <p class="text-sm tabular-nums text-muted">
                {{ student.phone ?? student.email ?? "-" }}
                · inscrit le {{ formatDate(student.registered_at) }}
              </p>
              <p v-if="student.referrer_name" class="text-sm text-amber-700 dark:text-amber-300">
                <i class="pi pi-star-fill mr-1 text-xs" />Apporté par {{ student.referrer_name }}
              </p>
            </div>
          </div>

          <div class="flex flex-wrap items-center gap-3">
            <span
              class="inline-flex items-center gap-1.5 rounded-full px-3 py-1.5 text-sm font-semibold"
              :class="statusUi(student.status).badge"
            >
              <span class="size-2 rounded-full" :class="statusUi(student.status).dot" />
              {{ statusUi(student.status).label }} · {{ lastActivityLabel(student).toLowerCase() }}
            </span>

            <span
              v-if="student.subscription"
              class="inline-flex items-center gap-1.5 rounded-full px-3 py-1.5 text-sm font-semibold"
              :class="
                student.subscription.days_left < 0
                  ? 'bg-card-2 text-muted'
                  : student.subscription.days_left <= 7
                    ? 'bg-red-100 text-red-700 dark:bg-red-500/15 dark:text-red-300'
                    : 'bg-card-2 text-ink'
              "
            >
              <i class="pi pi-crown text-xs" />
              <template v-if="student.subscription.days_left < 0">Abonnement expiré</template>
              <template v-else>
                {{ student.subscription.is_trial ? "Essai" : "Payé" }} · J-{{ student.subscription.days_left }}
              </template>
            </span>
            <span v-else class="rounded-full bg-card-2 px-3 py-1.5 text-sm font-semibold text-muted">
              Sans abonnement
            </span>

            <a
              v-if="student.phone"
              :href="whatsappUrl(student)"
              target="_blank"
              rel="noopener"
              class="inline-flex items-center gap-2 rounded-xl bg-[#25D366] px-4 py-2 text-sm font-bold text-white shadow-soft transition-all duration-300 ease-spring hover:-translate-y-0.5 hover:bg-[#1ebe5a]"
            >
              <i class="pi pi-whatsapp" />
              Relancer
            </a>
          </div>
        </div>
      </section>

      <!-- Résumé par épreuve -->
      <div class="grid grid-cols-2 gap-3 sm:gap-4 lg:grid-cols-4">
        <div
          v-for="skill in SKILLS"
          :key="skill.key"
          class="rounded-card border border-line bg-card p-4 shadow-soft sm:p-5"
        >
          <p class="text-xs font-semibold uppercase tracking-wider text-faint">{{ skill.label }}</p>
          <template v-if="student[skill.key].count">
            <p
              class="mt-1 font-heading text-2xl font-extrabold tabular-nums"
              :class="scoreClass(student[skill.key].last_score, skill.max)"
            >
              {{ formatScore(student[skill.key].last_score) }}<span class="text-sm font-semibold text-faint">/{{ skill.max }}</span>
            </p>
            <p class="mt-1 text-xs text-muted">
              {{ student[skill.key].count }} fait{{ (student[skill.key].count ?? 0) > 1 ? "s" : "" }}
              · moy. {{ formatScore(student[skill.key].average) }}
              · max {{ formatScore(student[skill.key].best_score) }}
            </p>
          </template>
          <p v-else class="mt-2 text-sm text-faint">Pas encore travaillé</p>
        </div>
      </div>

      <!-- Calendrier d'activité -->
      <section class="account-section">
        <div class="mb-4 flex items-center justify-between gap-3">
          <h2 class="font-heading text-base font-bold text-ink">Activité des 8 dernières semaines</h2>
          <span class="text-xs text-muted">
            {{ student.active_days_last_7 }}/7 jours actifs cette semaine
          </span>
        </div>
        <div class="flex gap-1.5 overflow-x-auto pb-1">
          <div class="flex shrink-0 flex-col gap-1.5 pr-1 text-[0.65rem] leading-4 text-faint">
            <span v-for="d in DAY_LABELS" :key="d" class="h-4">{{ d }}</span>
          </div>
          <div v-for="(week, w) in heatmapWeeks" :key="w" class="flex shrink-0 flex-col gap-1.5">
            <span
              v-for="day in week"
              :key="day.date"
              class="size-4 rounded"
              :class="heatClass(day.count)"
              :title="`${formatDate(day.date)} : ${day.count} action${day.count > 1 ? 's' : ''}`"
            />
          </div>
        </div>
      </section>

      <!-- Séries -->
      <section class="account-section">
        <h2 class="account-section__title">Séries travaillées</h2>

        <p v-if="!detail.series.length" class="text-sm text-faint">Aucune série commencée.</p>

        <div v-else class="flex flex-col gap-3">
          <div
            v-for="serie in detail.series"
            :key="serie.series_id"
            class="overflow-hidden rounded-2xl border border-line"
          >
            <button
              type="button"
              class="flex w-full flex-col gap-2 bg-card p-4 text-left sm:flex-row sm:items-center sm:justify-between"
              :aria-expanded="openSeries.includes(serie.series_id)"
              @click="toggleSeries(serie.series_id)"
            >
              <div class="flex items-center gap-3">
                <span class="grid size-10 shrink-0 place-items-center rounded-leaf bg-primary/10 font-heading text-sm font-bold text-primary">
                  {{ serie.series_number ?? "-" }}
                </span>
                <div class="min-w-0">
                  <p class="font-heading text-sm font-bold text-ink">Série {{ serie.series_number ?? "-" }}</p>
                  <p class="text-xs text-muted">
                    {{ serie.attempts_count }} tentative{{ serie.attempts_count > 1 ? "s" : "" }}
                    · dernière le {{ formatDate(serie.last_attempt_at) }}
                  </p>
                </div>
              </div>
              <div class="flex items-center gap-4 self-end sm:self-auto">
                <span v-if="serie.best_co != null" class="text-sm text-muted">
                  CO max <strong class="tabular-nums" :class="scoreClass(serie.best_co, 699)">{{ serie.best_co }}</strong>
                </span>
                <span v-if="serie.best_ce != null" class="text-sm text-muted">
                  CE max <strong class="tabular-nums" :class="scoreClass(serie.best_ce, 699)">{{ serie.best_ce }}</strong>
                </span>
                <i
                  class="pi pi-angle-down text-faint transition-transform duration-300"
                  :class="openSeries.includes(serie.series_id) ? 'rotate-180' : ''"
                />
              </div>
            </button>

            <div v-if="openSeries.includes(serie.series_id)" class="overflow-x-auto border-t border-line bg-canvas/60">
              <table class="w-full min-w-160 text-sm">
                <thead>
                  <tr class="text-left text-xs uppercase tracking-wider text-faint">
                    <th class="px-4 py-2.5 font-semibold">Tentative</th>
                    <th class="px-4 py-2.5 font-semibold">Date</th>
                    <th class="px-4 py-2.5 font-semibold">Statut</th>
                    <th class="px-4 py-2.5 font-semibold">Durée</th>
                    <th class="px-4 py-2.5 font-semibold">CO</th>
                    <th class="px-4 py-2.5 font-semibold">CE</th>
                  </tr>
                </thead>
                <tbody>
                  <tr
                    v-for="(attempt, idx) in serie.attempts"
                    :key="attempt.attempt_id"
                    class="border-t border-line"
                  >
                    <td class="px-4 py-2.5 font-heading font-bold text-muted">
                      T{{ serie.attempts.length - idx }}
                    </td>
                    <td class="px-4 py-2.5 text-ink">{{ formatDate(attempt.started_at, true) }}</td>
                    <td class="px-4 py-2.5">
                      <span
                        class="inline-flex rounded-full px-2 py-0.5 text-xs font-semibold"
                        :class="attemptStatusUi(attempt.status).badge"
                      >
                        {{ attemptStatusUi(attempt.status).label }}
                      </span>
                    </td>
                    <td class="px-4 py-2.5 tabular-nums text-ink">{{ formatDuration(attempt.duration_seconds) }}</td>
                    <td class="px-4 py-2.5">
                      <template v-if="attempt.co_score != null">
                        <span class="font-heading font-bold tabular-nums" :class="scoreClass(attempt.co_score, 699)">
                          {{ attempt.co_score }}
                        </span>
                        <span class="text-xs text-faint"> ({{ attempt.co_correct }}/{{ attempt.co_total }})</span>
                      </template>
                      <span v-else class="text-faint">-</span>
                    </td>
                    <td class="px-4 py-2.5">
                      <template v-if="attempt.ce_score != null">
                        <span class="font-heading font-bold tabular-nums" :class="scoreClass(attempt.ce_score, 699)">
                          {{ attempt.ce_score }}
                        </span>
                        <span class="text-xs text-faint"> ({{ attempt.ce_correct }}/{{ attempt.ce_total }})</span>
                      </template>
                      <span v-else class="text-faint">-</span>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </section>

      <!-- Expression écrite -->
      <section class="account-section">
        <h2 class="account-section__title">Expressions écrites</h2>

        <p v-if="!detail.written_expressions.length" class="text-sm text-faint">Aucune expression écrite corrigée.</p>

        <div v-else class="grid grid-cols-1 gap-3 xl:grid-cols-2">
          <article
            v-for="(ee, i) in detail.written_expressions"
            :key="i"
            class="rounded-2xl border border-line bg-card p-4"
          >
            <div class="mb-3 flex items-start justify-between gap-3">
              <div class="min-w-0">
                <span
                  class="inline-flex rounded-full px-2 py-0.5 text-[0.6875rem] font-bold"
                  :class="
                    ee.source === 'simulator'
                      ? 'bg-sky-100 text-sky-700 dark:bg-sky-500/15 dark:text-sky-300'
                      : 'bg-primary/10 text-primary'
                  "
                >
                  {{ ee.source === "simulator" ? "Simulateur" : `Série ${ee.series_number ?? "-"}` }}
                </span>
                <p class="mt-1 text-xs text-muted">{{ formatDate(ee.submitted_at, true) }}</p>
                <p v-if="ee.subject" class="mt-1 line-clamp-2 text-xs text-faint">{{ ee.subject }}</p>
              </div>
              <div class="shrink-0 text-right">
                <p class="font-heading text-xl font-extrabold tabular-nums" :class="scoreClass(ee.overall_score, 20)">
                  {{ formatScore(ee.overall_score) }}<span class="text-xs font-semibold text-faint">/20</span>
                </p>
                <p v-if="ee.cecrl_level" class="text-xs font-semibold text-muted">Niveau {{ ee.cecrl_level }}</p>
              </div>
            </div>

            <div class="grid grid-cols-5 gap-2">
              <div v-for="c in EE_CRITERIA" :key="c.key" class="min-w-0">
                <p class="truncate text-[0.65rem] text-faint">{{ c.label }}</p>
                <div class="mt-1 h-1.5 overflow-hidden rounded-full bg-card-2">
                  <div
                    class="brand-gradient h-full rounded-full"
                    :style="{ width: `${Math.min(100, ((ee[c.key] ?? 0) / c.max) * 100)}%` }"
                  />
                </div>
                <p class="mt-0.5 text-[0.65rem] font-semibold tabular-nums text-muted">
                  {{ formatScore(ee[c.key]) }}/{{ c.max }}
                </p>
              </div>
            </div>
          </article>
        </div>
      </section>

      <!-- Expression orale -->
      <section class="account-section">
        <h2 class="account-section__title">Expressions orales</h2>

        <p v-if="!detail.oral_expressions.length" class="text-sm text-faint">Aucune expression orale corrigée.</p>

        <ul v-else class="divide-y divide-line">
          <li
            v-for="(eo, i) in detail.oral_expressions"
            :key="i"
            class="flex flex-wrap items-center gap-3 py-3 first:pt-0 last:pb-0"
          >
            <span class="grid size-10 shrink-0 place-items-center rounded-leaf bg-primary/10 font-heading text-sm font-bold text-primary">
              T{{ eo.task_number }}
            </span>
            <div class="min-w-0 flex-1">
              <p class="text-sm font-semibold text-ink">
                Tâche {{ eo.task_number }}
                <span v-if="eo.series_number" class="font-normal text-muted">· Série {{ eo.series_number }}</span>
              </p>
              <p class="text-xs text-muted">
                {{ formatDate(eo.completed_at, true) }} · {{ formatDuration(eo.spoken_duration_seconds) }} de parole
              </p>
            </div>
            <span
              v-if="eo.capped"
              class="rounded-full bg-amber-100 px-2 py-0.5 text-[0.6875rem] font-bold text-amber-700 dark:bg-amber-500/15 dark:text-amber-300"
            >
              Plafonné (durée)
            </span>
            <p class="font-heading text-lg font-extrabold tabular-nums" :class="scoreClass(eo.total_score, 20)">
              {{ formatScore(eo.total_score) }}<span class="text-xs font-semibold text-faint">/20</span>
            </p>
          </li>
        </ul>
      </section>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { StudentTrackingDetail } from "#shared/api/models/StudentTrackingDetail";
import type { SuccessResponse_StudentTrackingDetail_ } from "#shared/api/models/SuccessResponse_StudentTrackingDetail_";

const props = defineProps<{
  endpoint: string;
  backLink: string;
}>();

const {
  statusUi,
  attemptStatusUi,
  initials,
  lastActivityLabel,
  formatScore,
  scoreClass,
  formatDuration,
  formatDate,
  whatsappUrl,
} = useStudentTracking();

const { get } = useApi();

const loading = ref(true);
const detail = ref<StudentTrackingDetail | null>(null);
const openSeries = ref<string[]>([]);

const student = computed(() => detail.value!.student);

const SKILLS = [
  { key: "co", label: "Compréhension orale", max: 699 },
  { key: "ce", label: "Compréhension écrite", max: 699 },
  { key: "ee", label: "Expression écrite", max: 20 },
  { key: "eo", label: "Expression orale", max: 20 },
] as const;

const EE_CRITERIA = [
  { key: "structure_score", label: "Structure", max: 5 },
  { key: "cohesion_score", label: "Cohésion", max: 4 },
  { key: "vocabulary_score", label: "Vocabulaire", max: 4 },
  { key: "grammar_score", label: "Grammaire", max: 3 },
  { key: "task_score", label: "Tâche", max: 4 },
] as const;

const DAY_LABELS = ["L", "M", "M", "J", "V", "S", "D"];

onMounted(async () => {
  try {
    const res = await get<SuccessResponse_StudentTrackingDetail_>(props.endpoint);
    detail.value = res.data ?? null;
    // La série la plus récente est ouverte par défaut
    const first = detail.value?.series[0];
    if (first) openSeries.value = [first.series_id];
  } catch {
    detail.value = null;
  } finally {
    loading.value = false;
  }
});

function toggleSeries(id: string) {
  openSeries.value = openSeries.value.includes(id)
    ? openSeries.value.filter((s) => s !== id)
    : [...openSeries.value, id];
}

// Calendrier : le backend renvoie des jours consécutifs à partir d'un lundi
const heatmapWeeks = computed(() => {
  const days = detail.value?.heatmap ?? [];
  const weeks: (typeof days)[] = [];
  for (let i = 0; i < days.length; i += 7) weeks.push(days.slice(i, i + 7));
  return weeks;
});

function heatClass(count: number): string {
  if (count === 0) return "bg-card-2";
  if (count <= 5) return "bg-primary/25";
  if (count <= 20) return "bg-primary/50";
  if (count <= 40) return "bg-primary/75";
  return "bg-primary";
}
</script>
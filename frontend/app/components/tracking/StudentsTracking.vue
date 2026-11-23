<template>
  <div>
    <!-- Compteurs (cliquables) -->
    <div class="mb-6 grid grid-cols-2 gap-3 sm:gap-4 lg:grid-cols-4">
      <button
        v-for="card in statusCards"
        :key="card.value"
        type="button"
        class="flex items-center gap-3.5 rounded-card border bg-card p-4 text-left shadow-soft transition-all duration-200 hover:-translate-y-0.5"
        :class="statusFilter === card.value ? 'border-primary/40 ring-2 ring-primary/20' : 'border-line'"
        @click="statusFilter = statusFilter === card.value ? 'all' : card.value"
      >
        <span class="grid size-11 shrink-0 place-items-center rounded-leaf" :class="card.iconClass">
          <i :class="card.icon" />
        </span>
        <div class="min-w-0">
          <p class="truncate text-xs font-semibold uppercase tracking-wider text-faint">{{ card.label }}</p>
          <p class="font-heading text-2xl font-extrabold tabular-nums text-ink">{{ countByStatus[card.value] ?? 0 }}</p>
        </div>
      </button>
    </div>

    <!-- Tableau -->
    <div class="overflow-hidden rounded-card border border-line bg-card shadow-soft">
      <DataTable
        :value="filteredRows"
        :loading="loading"
        paginator
        :rows="20"
        :rows-per-page-options="[20, 50, 100]"
        striped-rows
        row-hover
        class="p-datatable-sm [&_tbody_tr]:cursor-pointer"
        @row-click="openDetail($event.data)"
      >
        <template #header>
          <div class="flex flex-col gap-3 lg:flex-row lg:items-center">
            <IconField class="w-full lg:w-72">
              <InputIcon class="pi pi-search" />
              <InputText
                v-model="search"
                placeholder="Nom ou téléphone..."
                aria-label="Rechercher un étudiant"
                fluid
              />
            </IconField>
            <Select
              v-model="statusFilter"
              :options="statusOptions"
              option-label="label"
              option-value="value"
              aria-label="Filtrer par statut"
              class="w-full lg:w-48"
            />
            <Select
              v-model="subscriptionFilter"
              :options="subscriptionOptions"
              option-label="label"
              option-value="value"
              aria-label="Filtrer par abonnement"
              class="w-full lg:w-56"
            />
            <div class="flex items-center gap-3 lg:ml-auto">
              <span class="text-sm text-muted">
                <span class="font-semibold tabular-nums text-ink">{{ filteredRows.length }}</span>
                étudiant{{ filteredRows.length > 1 ? "s" : "" }}
              </span>
              <Button
                icon="pi pi-refresh"
                outlined
                rounded
                aria-label="Actualiser"
                :loading="loading"
                @click="fetchRows"
              />
            </div>
          </div>
        </template>

        <template #empty>
          <div class="flex flex-col items-center py-12 text-center">
            <span class="mb-3 grid size-14 place-items-center rounded-leaf bg-card-2 text-faint">
              <i class="pi pi-users text-2xl" />
            </span>
            <p class="text-sm font-medium text-muted">Aucun étudiant ne correspond à ces filtres.</p>
          </div>
        </template>

        <!-- Étudiant -->
        <Column header="Étudiant" style="min-width: 210px">
          <template #body="{ data }">
            <div class="flex items-center gap-3">
              <span class="grid size-9 shrink-0 place-items-center rounded-leaf bg-primary/10 font-heading text-xs font-bold text-primary">
                {{ initials(data) }}
              </span>
              <div class="min-w-0">
                <p class="truncate text-sm font-semibold leading-tight text-ink">
                  {{ data.first_name }} {{ data.last_name }}
                </p>
                <p class="truncate text-xs tabular-nums text-muted">{{ data.phone ?? data.email ?? "-" }}</p>
                <p v-if="showReferrer && data.referrer_name" class="truncate text-xs text-amber-700 dark:text-amber-300">
                  <i class="pi pi-star-fill mr-1 text-[0.6rem]" />{{ data.referrer_name }}
                </p>
              </div>
            </div>
          </template>
        </Column>

        <!-- Statut -->
        <Column header="Statut" style="min-width: 160px">
          <template #body="{ data }">
            <span
              class="inline-flex items-center gap-1.5 rounded-full px-2.5 py-1 text-xs font-semibold"
              :class="statusUi(data.status).badge"
            >
              <span class="size-1.5 rounded-full" :class="statusUi(data.status).dot" />
              {{ statusUi(data.status).label }}
            </span>
            <p class="mt-1 text-xs text-muted">{{ lastActivityLabel(data) }}</p>
            <p v-if="data.status !== Status.NEVER_STARTED" class="text-xs text-faint">
              {{ data.active_days_last_7 }}/7 jours actifs
            </p>
          </template>
        </Column>

        <!-- Abonnement -->
        <Column header="Abonnement" style="min-width: 130px">
          <template #body="{ data }">
            <template v-if="data.subscription">
              <span
                class="inline-flex rounded-full px-2 py-0.5 text-[0.6875rem] font-bold"
                :class="
                  data.subscription.days_left < 0
                    ? 'bg-card-2 text-muted'
                    : data.subscription.is_trial
                      ? 'bg-sky-100 text-sky-700 dark:bg-sky-500/15 dark:text-sky-300'
                      : 'bg-emerald-100 text-emerald-700 dark:bg-emerald-500/15 dark:text-emerald-300'
                "
              >
                {{ data.subscription.days_left < 0 ? "Expiré" : data.subscription.is_trial ? "Essai" : "Payé" }}
              </span>
              <p
                v-if="data.subscription.days_left >= 0"
                class="mt-1 text-xs font-semibold tabular-nums"
                :class="data.subscription.days_left <= 7 ? 'text-red-600 dark:text-red-400' : 'text-muted'"
              >
                J-{{ data.subscription.days_left }}
              </p>
            </template>
            <span v-else class="text-xs text-faint">Aucun</span>
          </template>
        </Column>

        <!-- CO / CE / EE / EO -->
        <Column v-for="skill in SKILLS" :key="skill.key" :header="skill.label" style="min-width: 110px">
          <template #body="{ data }">
            <template v-if="data[skill.key].count">
              <p
                v-if="data[skill.key].last_score != null"
                class="flex items-center gap-1 font-heading text-sm font-bold tabular-nums"
                :class="scoreClass(data[skill.key].last_score, skill.max)"
              >
                {{ formatScore(data[skill.key].last_score) }}<span class="text-xs font-semibold text-faint">/{{ skill.max }}</span>
                <i
                  v-if="data[skill.key].trend != null && data[skill.key].trend !== 0"
                  :class="[
                    data[skill.key].trend > 0 ? 'pi pi-arrow-up text-emerald-600' : 'pi pi-arrow-down text-red-600',
                    'text-[0.6rem]',
                  ]"
                />
              </p>
              <p class="text-xs text-faint">
                {{ data[skill.key].count }} fait{{ data[skill.key].count > 1 ? "s" : "" }}
                <template v-if="data[skill.key].average != null">· moy. {{ formatScore(data[skill.key].average) }}</template>
              </p>
            </template>
            <span v-else class="text-xs text-faint">Aucun</span>
          </template>
        </Column>

        <!-- Relance -->
        <Column header="Relance" style="min-width: 90px" :exportable="false">
          <template #body="{ data }">
            <a
              v-if="data.phone"
              v-tooltip.top="'Relancer sur WhatsApp'"
              :href="whatsappUrl(data)"
              target="_blank"
              rel="noopener"
              class="inline-flex size-9 items-center justify-center rounded-full bg-[#25D366]/15 text-[#128C7E] transition-colors hover:bg-[#25D366]/25 dark:text-[#25D366]"
              aria-label="Relancer sur WhatsApp"
              @click.stop
            >
              <i class="pi pi-whatsapp" />
            </a>
            <span v-else class="text-xs text-faint">Pas de numéro</span>
          </template>
        </Column>
      </DataTable>
    </div>
  </div>
</template>

<script setup lang="ts">
import { StudentTrackingRow } from "#shared/api/models/StudentTrackingRow";
import type { SuccessResponse_list_StudentTrackingRow__ } from "#shared/api/models/SuccessResponse_list_StudentTrackingRow__";

const props = defineProps<{
  endpoint: string;
  // Base de l'URL de la fiche détaillée, ex. "/admin/suivi"
  detailBase: string;
  showReferrer?: boolean;
}>();

const {
  Status,
  statusUi,
  initials,
  lastActivityLabel,
  formatScore,
  scoreClass,
  whatsappUrl,
} = useStudentTracking();

const { get } = useApi();
const toast = useToast();

const loading = ref(true);
const rows = ref<StudentTrackingRow[]>([]);
const search = ref("");
const statusFilter = ref<"all" | "to_handle" | StudentTrackingRow.status>("to_handle");
const subscriptionFilter = ref<"all" | "paid" | "trial" | "expiring" | "none">("all");

const SKILLS = [
  { key: "co", label: "CO", max: 699 },
  { key: "ce", label: "CE", max: 699 },
  { key: "ee", label: "EE", max: 20 },
  { key: "eo", label: "EO", max: 20 },
] as const;

const statusCards = [
  { value: Status.INACTIVE, label: "Inactifs", icon: "pi pi-exclamation-triangle", iconClass: "bg-red-100 text-red-600 dark:bg-red-500/15 dark:text-red-300" },
  { value: Status.FOLLOW_UP, label: "À relancer", icon: "pi pi-bell", iconClass: "bg-amber-100 text-amber-700 dark:bg-amber-500/15 dark:text-amber-300" },
  { value: Status.NEVER_STARTED, label: "Jamais commencé", icon: "pi pi-hourglass", iconClass: "bg-card-2 text-muted" },
  { value: Status.ACTIVE, label: "Actifs", icon: "pi pi-check-circle", iconClass: "bg-emerald-100 text-emerald-700 dark:bg-emerald-500/15 dark:text-emerald-300" },
];

const statusOptions = [
  { label: "À traiter", value: "to_handle" },
  { label: "Tous les statuts", value: "all" },
  { label: "Inactifs", value: Status.INACTIVE },
  { label: "À relancer", value: Status.FOLLOW_UP },
  { label: "Jamais commencé", value: Status.NEVER_STARTED },
  { label: "Actifs", value: Status.ACTIVE },
];

const subscriptionOptions = [
  { label: "Tous les abonnements", value: "all" },
  { label: "Payés", value: "paid" },
  { label: "Essai", value: "trial" },
  { label: "Expire dans 7 jours", value: "expiring" },
  { label: "Expiré ou sans abonnement", value: "none" },
];

const TO_HANDLE = [Status.INACTIVE, Status.FOLLOW_UP, Status.NEVER_STARTED];

async function fetchRows() {
  loading.value = true;
  try {
    const res = await get<SuccessResponse_list_StudentTrackingRow__>(props.endpoint);
    rows.value = res.data ?? [];
  } catch {
    toast.add({ severity: "error", summary: "Erreur de chargement", life: 3000 });
  } finally {
    loading.value = false;
  }
}

onMounted(fetchRows);

function openDetail(row: StudentTrackingRow) {
  navigateTo(`${props.detailBase}/${row.user_id}`);
}

const countByStatus = computed(() => {
  const counts: Record<string, number> = {};
  for (const r of rows.value) counts[r.status] = (counts[r.status] ?? 0) + 1;
  return counts;
});

const filteredRows = computed(() => {
  const q = search.value.trim().toLowerCase();
  const qDigits = q.replace(/\D/g, "");

  return rows.value.filter((r) => {
    if (statusFilter.value === "to_handle" && !TO_HANDLE.includes(r.status)) return false;
    if (statusFilter.value !== "all" && statusFilter.value !== "to_handle" && r.status !== statusFilter.value) {
      return false;
    }

    const sub = r.subscription;
    const isLive = !!sub && sub.days_left >= 0;
    if (subscriptionFilter.value === "paid" && !(isLive && !sub!.is_trial)) return false;
    if (subscriptionFilter.value === "trial" && !(isLive && sub!.is_trial)) return false;
    if (subscriptionFilter.value === "expiring" && !(isLive && sub!.days_left <= 7)) return false;
    if (subscriptionFilter.value === "none" && isLive) return false;

    if (!q) return true;
    const name = `${r.first_name} ${r.last_name}`.toLowerCase();
    const phoneMatch = qDigits.length >= 3 && (r.phone ?? "").replace(/\D/g, "").includes(qDigits);
    return name.includes(q) || phoneMatch;
  });
});
</script>
<template>
  <div>
    <!-- En-tête -->
    <div class="mb-6 flex items-center justify-between gap-4">
      <div>
        <h1 class="font-heading text-2xl font-extrabold tracking-tight text-ink">Dashboard</h1>
        <p class="mt-0.5 text-sm text-muted">Vue d'ensemble de la plateforme</p>
      </div>
      <Button
        icon="pi pi-refresh"
        outlined
        rounded
        aria-label="Actualiser"
        :loading="loading"
        @click="fetchAll"
      />
    </div>

    <!-- Chargement -->
    <div v-if="loading" class="mb-6 grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
      <Skeleton v-for="i in 8" :key="i" height="104px" border-radius="1.25rem" />
    </div>

    <template v-else-if="stats">
      <!-- ── KPIs ──────────────────────────────────────────── -->
      <div class="mb-6 grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <div
          v-for="kpi in kpis"
          :key="kpi.label"
          class="flex items-center gap-4 rounded-card border border-line bg-card p-5 shadow-soft transition-all duration-300 ease-spring hover:-translate-y-0.5 hover:shadow-lift"
        >
          <span class="grid size-12 shrink-0 place-items-center rounded-leaf" :class="kpi.iconBg">
            <i :class="[kpi.icon, kpi.iconColor, 'text-xl']" />
          </span>
          <div class="min-w-0">
            <p class="truncate text-xs font-semibold uppercase tracking-wider text-faint">{{ kpi.label }}</p>
            <p class="font-heading text-2xl font-extrabold tabular-nums text-ink">{{ kpi.value }}</p>
            <p v-if="kpi.sub" class="truncate text-xs text-muted">{{ kpi.sub }}</p>
          </div>
        </div>
      </div>

      <!-- ── Consommation de l'IA ──────────────────────────── -->
      <section class="mb-6 rounded-card border border-line bg-card p-5 shadow-soft">
        <header class="mb-4 flex flex-wrap items-center justify-between gap-2 border-b border-line pb-3.5">
          <div class="flex items-center gap-2.5">
            <span class="grid size-8 place-items-center rounded-lg bg-violet-100 text-violet-600 dark:bg-violet-500/15 dark:text-violet-300">
              <i class="pi pi-sparkles text-sm" />
            </span>
            <h2 class="font-heading text-sm font-bold text-ink">Consommation de l'IA</h2>
          </div>
          <p class="text-xs text-faint">Corrections EE (séries et simulateur) · 1 $ ≈ {{ FCFA_PER_USD }} FCFA</p>
        </header>

        <div class="grid grid-cols-2 gap-3 lg:grid-cols-4">
          <div v-for="item in aiStats" :key="item.label" class="rounded-2xl border border-line bg-card-2/50 p-4">
            <p class="text-xs font-semibold text-muted">{{ item.label }}</p>
            <p class="mt-1 font-heading text-xl font-extrabold tabular-nums text-ink">{{ item.value }}</p>
            <p v-if="item.sub" class="mt-0.5 text-xs tabular-nums text-faint">{{ item.sub }}</p>
          </div>
        </div>
      </section>

      <!-- ── Graphiques ────────────────────────────────────── -->
      <div v-if="analytics" class="mb-6 grid grid-cols-1 gap-4 lg:grid-cols-2">
        <!-- Nouveaux utilisateurs -->
        <section class="rounded-card border border-line bg-card p-5 shadow-soft">
          <header class="mb-4 flex items-center gap-2.5 border-b border-line pb-3.5">
            <span class="grid size-8 place-items-center rounded-lg bg-primary/10 text-primary">
              <i class="pi pi-users text-sm" />
            </span>
            <h2 class="font-heading text-sm font-bold text-ink">
              Nouveaux utilisateurs <span class="font-medium text-faint">(6 mois)</span>
            </h2>
          </header>
          <Chart type="bar" :data="usersChartData" :options="chartOptions" class="h-56" />
        </section>

        <!-- Revenus -->
        <section class="rounded-card border border-line bg-card p-5 shadow-soft">
          <header class="mb-4 flex items-center gap-2.5 border-b border-line pb-3.5">
            <span class="grid size-8 place-items-center rounded-lg bg-accent-100 text-accent-800 dark:bg-accent-500/15 dark:text-accent-300">
              <i class="pi pi-wallet text-sm" />
            </span>
            <h2 class="font-heading text-sm font-bold text-ink">
              Revenus FCFA <span class="font-medium text-faint">(6 mois)</span>
            </h2>
          </header>
          <Chart type="line" :data="revenueChartData" :options="chartOptions" class="h-56" />
        </section>

        <!-- Abonnements -->
        <section class="rounded-card border border-line bg-card p-5 shadow-soft lg:col-span-2">
          <header class="mb-4 flex items-center gap-2.5 border-b border-line pb-3.5">
            <span class="grid size-8 place-items-center rounded-lg bg-emerald-100 text-emerald-700 dark:bg-emerald-500/15 dark:text-emerald-300">
              <i class="pi pi-star text-sm" />
            </span>
            <h2 class="font-heading text-sm font-bold text-ink">
              Abonnements <span class="font-medium text-faint">(6 mois)</span>
            </h2>
          </header>
          <Chart type="bar" :data="subscriptionsChartData" :options="chartOptionsWithLegend" class="h-56" />
        </section>
      </div>

      <!-- ── Accès rapides ──────────────────────────────────── -->
      <section class="rounded-card border border-line bg-card p-5 shadow-soft">
        <h2 class="mb-4 border-b border-line pb-3.5 font-heading text-sm font-bold text-ink">Accès rapides</h2>
        <div class="grid grid-cols-2 gap-3 md:grid-cols-4">
          <NuxtLink
            v-for="link in quickLinks"
            :key="link.to"
            :to="link.to"
            class="group flex flex-col items-center gap-2.5 rounded-2xl border border-line bg-card-2/50 p-4 text-center transition-all duration-300 ease-spring hover:-translate-y-0.5 hover:border-primary/40 hover:bg-card hover:shadow-lift"
          >
            <span
              class="grid size-11 place-items-center rounded-leaf bg-primary/10 text-primary transition-colors duration-300 group-hover:bg-primary group-hover:text-primary-contrast"
            >
              <i :class="[link.icon, 'text-lg']" />
            </span>
            <span class="text-xs font-semibold text-muted group-hover:text-ink">{{ link.label }}</span>
          </NuxtLink>
        </div>
      </section>
    </template>
  </div>
</template>

<script setup lang="ts">
import type { AnalyticsData } from "#shared/api/models/AnalyticsData";
import type { DashboardStats } from "#shared/api/models/DashboardStats";
import type { SuccessResponse_AnalyticsData_ } from "#shared/api/models/SuccessResponse_AnalyticsData_";
import type { SuccessResponse_DashboardStats_ } from "#shared/api/models/SuccessResponse_DashboardStats_";
import { site } from "~/config/site";

definePageMeta({ layout: "admin", middleware: "admin" });

// Taux indicatif pour convertir le coût de l'IA
const FCFA_PER_USD = 600;

const { get } = useApi();
const toast = useToast();

const loading = ref(true);
const stats = ref<DashboardStats | null>(null);
const analytics = ref<AnalyticsData | null>(null);

async function fetchAll() {
  loading.value = true;
  try {
    const [statsRes, analyticsRes] = await Promise.all([
      get<SuccessResponse_DashboardStats_>("/v1/stats/dashboard"),
      get<SuccessResponse_AnalyticsData_>("/v1/stats/analytics"),
    ]);
    stats.value = statsRes.data ?? null;
    analytics.value = analyticsRes.data ?? null;
  } catch {
    toast.add({ severity: "error", summary: "Erreur de chargement du dashboard", life: 3000 });
  } finally {
    loading.value = false;
  }
}

onMounted(fetchAll);

// ── Formatage ─────────────────────────────────────────────────
const fcfa = (n: number) => Math.round(n).toLocaleString("fr-FR");
const usd = (n: number) => `${n.toFixed(n < 1 ? 3 : 2)} $`;

// ── KPIs ──────────────────────────────────────────────────────
const kpis = computed(() => {
  const s = stats.value;
  if (!s) return [];
  return [
    { label: "Utilisateurs", value: s.total_users, icon: "pi pi-users", iconBg: "bg-blue-50 dark:bg-blue-500/15", iconColor: "text-blue-500", sub: null },
    { label: "Abonnements actifs", value: s.active_subscriptions, icon: "pi pi-crown", iconBg: "bg-amber-50 dark:bg-amber-500/15", iconColor: "text-amber-500", sub: "Non expirés" },
    { label: "Tentatives", value: s.total_attempts.toLocaleString("fr-FR"), icon: "pi pi-list", iconBg: "bg-purple-50 dark:bg-purple-500/15", iconColor: "text-purple-500", sub: null },
    { label: "Séries actives", value: s.active_series, icon: "pi pi-book", iconBg: "bg-green-50 dark:bg-green-500/15", iconColor: "text-green-500", sub: null },
    { label: "Revenus (FCFA)", value: fcfa(s.total_revenue), icon: "pi pi-credit-card", iconBg: "bg-emerald-50 dark:bg-emerald-500/15", iconColor: "text-emerald-500", sub: "Total encaissé" },
    { label: "Ce mois", value: fcfa(s.monthly_revenue), icon: "pi pi-chart-line", iconBg: "bg-rose-50 dark:bg-rose-500/15", iconColor: "text-rose-500", sub: "Revenus FCFA" },
    { label: "Paiements", value: s.total_payments, icon: "pi pi-receipt", iconBg: "bg-sky-50 dark:bg-sky-500/15", iconColor: "text-sky-500", sub: "Complétés" },
    { label: "Corrections IA", value: s.ai_corrections ?? 0, icon: "pi pi-sparkles", iconBg: "bg-violet-50 dark:bg-violet-500/15", iconColor: "text-violet-500", sub: `${s.ai_corrections_month ?? 0} ce mois` },
  ];
});

// ── Consommation de l'IA ──────────────────────────────────────
const aiStats = computed(() => {
  const s = stats.value;
  if (!s) return [];
  const month = s.ai_cost_month_usd ?? 0;
  const total = s.ai_cost_total_usd ?? 0;
  const avg = s.ai_avg_cost_usd ?? 0;
  return [
    { label: "Coût ce mois", value: `${fcfa(month * FCFA_PER_USD)} FCFA`, sub: usd(month) },
    { label: "Coût total", value: `${fcfa(total * FCFA_PER_USD)} FCFA`, sub: usd(total) },
    { label: "Coût moyen / correction", value: `${fcfa(avg * FCFA_PER_USD)} FCFA`, sub: usd(avg) },
    { label: "Durée moyenne", value: `${Math.round(s.ai_avg_duration_seconds ?? 0)} s`, sub: "par correction" },
  ];
});

// ── Graphiques ────────────────────────────────────────────────
const chartColors = {
  primary: "rgba(30, 64, 175, 0.85)",
  primaryBg: "rgba(30, 64, 175, 0.12)",
  accent: "rgba(245, 158, 11, 0.85)",
};

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: { legend: { display: false } },
  scales: {
    y: { beginAtZero: true, grid: { color: "rgba(0,0,0,0.05)" } },
    x: { grid: { display: false } },
  },
};

const chartOptionsWithLegend = {
  ...chartOptions,
  plugins: { legend: { display: true, position: "bottom" as const } },
};

const usersChartData = computed(() => {
  const monthly = analytics.value?.monthly_users ?? [];
  return {
    labels: monthly.map((m) => m.month),
    datasets: [
      {
        label: "Nouveaux utilisateurs",
        data: monthly.map((m) => m.nouveaux),
        backgroundColor: chartColors.primary,
        borderRadius: 6,
      },
    ],
  };
});

const revenueChartData = computed(() => {
  const monthly = analytics.value?.monthly_revenue ?? [];
  return {
    labels: monthly.map((m) => m.month),
    datasets: [
      {
        label: "Revenus",
        data: monthly.map((m) => m.revenue),
        borderColor: chartColors.primary,
        backgroundColor: chartColors.primaryBg,
        tension: 0.4,
        fill: true,
      },
    ],
  };
});

const subscriptionsChartData = computed(() => {
  const monthly = analytics.value?.monthly_subscriptions ?? [];
  return {
    labels: monthly.map((m) => m.month),
    datasets: [
      {
        label: "Nouveaux",
        data: monthly.map((m) => m.nouveaux),
        backgroundColor: chartColors.primary,
        borderRadius: 6,
      },
      {
        label: "Encore actifs",
        data: monthly.map((m) => m.actifs),
        backgroundColor: chartColors.accent,
        borderRadius: 6,
      },
    ],
  };
});

const quickLinks = [
  { to: "/admin/suivi", label: "Suivi des étudiants", icon: "pi pi-chart-line" },
  { to: "/admin/users", label: "Utilisateurs", icon: "pi pi-users" },
  { to: "/admin/series", label: "Séries", icon: "pi pi-list" },
  { to: "/admin/payments", label: "Paiements", icon: "pi pi-credit-card" },
];

useHead({ title: `Dashboard | Admin ${site.name}` });
</script>
<template>
  <div>
    <div
      class="mb-6 flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between"
    >
      <div>
        <h1
          class="font-heading text-2xl font-extrabold tracking-tight text-ink"
        >
          Blog
        </h1>
        <p class="mt-0.5 text-sm text-muted">
          {{ articles.filter((a) => a.status === "published").length }}
          publié(s) ·
          {{ articles.filter((a) => a.status === "draft").length }} brouillon(s)
        </p>
      </div>
      <AppButton
        label="Nouvel article"
        icon="pi pi-plus"
        variant="gradient"
        @click="openNew"
      />
    </div>

    <div
      class="overflow-hidden rounded-card border border-line bg-card shadow-soft"
    >
      <DataTable
        :value="articles"
        :loading="loading"
        striped-rows
        class="p-datatable-sm"
      >
        <template #empty>
          <p class="py-10 text-center text-sm text-muted">
            Aucun article pour le moment.
          </p>
        </template>

        <Column header="Article" style="min-width: 260px">
          <template #body="{ data }">
            <p class="text-sm font-semibold text-ink">
              {{ data.title }}
              <span
                v-if="data.is_pillar"
                class="ml-1 rounded-full bg-primary/10 px-2 py-0.5 text-[0.65rem] font-bold text-primary"
                >Page principale</span
              >
            </p>
            <p class="text-xs text-faint">/blog/{{ data.slug }}</p>
          </template>
        </Column>

        <Column header="Thème" style="min-width: 150px">
          <template #body="{ data }">
            <span class="text-sm text-muted">{{
              blogThemeLabel(data.theme)
            }}</span>
          </template>
        </Column>

        <Column header="Statut" style="min-width: 110px">
          <template #body="{ data }">
            <span
              class="inline-flex rounded-full px-2.5 py-1 text-xs font-semibold"
              :class="
                data.status === 'published'
                  ? 'bg-emerald-100 text-emerald-700 dark:bg-emerald-500/15 dark:text-emerald-300'
                  : 'bg-card-2 text-muted'
              "
            >
              {{ data.status === "published" ? "Publié" : "Brouillon" }}
            </span>
          </template>
        </Column>

        <Column header="Mis à jour" style="min-width: 130px">
          <template #body="{ data }">
            <span class="text-sm text-muted">{{
              formatBlogDate(data.updated_at)
            }}</span>
          </template>
        </Column>

        <Column header="Actions" style="min-width: 140px">
          <template #body="{ data }">
            <div class="flex items-center gap-1">
              <Button
                v-tooltip.top="'Modifier'"
                icon="pi pi-pencil"
                text
                rounded
                size="small"
                severity="secondary"
                aria-label="Modifier"
                @click="openEdit(data.id)"
              />
              <Button
                v-if="data.status === 'published'"
                v-tooltip.top="'Voir l\'article'"
                icon="pi pi-external-link"
                text
                rounded
                size="small"
                severity="secondary"
                aria-label="Voir l'article"
                @click="openPublic(data.slug)"
              />
              <Button
                v-tooltip.top="'Supprimer'"
                icon="pi pi-trash"
                text
                rounded
                size="small"
                severity="danger"
                aria-label="Supprimer"
                @click="toDelete = data"
              />
            </div>
          </template>
        </Column>
      </DataTable>
    </div>

    <Dialog
      :visible="!!toDelete"
      modal
      :draggable="false"
      :style="{ width: '26rem' }"
      :breakpoints="{ '640px': '94vw' }"
      header="Supprimer l'article"
      @update:visible="(v: boolean) => !v && (toDelete = null)"
    >
      <p class="leading-relaxed text-muted">
        Supprimer <strong class="text-ink">{{ toDelete?.title }}</strong> ?
        Cette action est irréversible.
      </p>
      <template #footer>
        <AppButton label="Annuler" variant="ghost" @click="toDelete = null" />
        <AppButton
          label="Supprimer"
          icon="pi pi-trash"
          variant="danger"
          :loading="deleting"
          @click="onDelete"
        />
      </template>
    </Dialog>
  </div>
</template>

<script setup lang="ts">
import type { ArticleAdmin } from "#shared/api/models/ArticleAdmin";
import { blogThemeLabel, formatBlogDate } from "~/utils/blogThemes";

definePageMeta({ layout: "admin", middleware: "admin" });

const { list, remove } = useBlogAdmin();
const toast = useToast();

const loading = ref(true);
const deleting = ref(false);
const articles = ref<ArticleAdmin[]>([]);
const toDelete = ref<ArticleAdmin | null>(null);

async function fetchArticles() {
  loading.value = true;
  try {
    articles.value = (await list()).data ?? [];
  } catch {
    toast.add({
      severity: "error",
      summary: "Erreur de chargement",
      life: 3000,
    });
  } finally {
    loading.value = false;
  }
}

function openPublic(slug: string) {
  window.open(`/blog/${slug}`, "_blank");
}

function openNew() {
  navigateTo("/admin/blog/nouveau");
}

function openEdit(id: string) {
  navigateTo(`/admin/blog/${id}`);
}

async function onDelete() {
  if (!toDelete.value) return;
  deleting.value = true;
  try {
    await remove(toDelete.value.id);
    toast.add({ severity: "success", summary: "Article supprimé", life: 3000 });
    toDelete.value = null;
    await fetchArticles();
  } catch {
    toast.add({
      severity: "error",
      summary: "Suppression impossible",
      life: 3000,
    });
  } finally {
    deleting.value = false;
  }
}

onMounted(fetchArticles);

useHead({ title: "Blog | Admin OCanada" });
</script>

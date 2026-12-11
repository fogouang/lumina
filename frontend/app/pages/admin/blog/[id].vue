<template>
  <div>
    <div class="mb-6 flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
      <div>
        <NuxtLink to="/admin/blog" class="mb-1 inline-flex items-center gap-2 text-sm text-muted hover:text-primary">
          <i class="pi pi-arrow-left text-xs" /> Tous les articles
        </NuxtLink>
        <h1 class="font-heading text-2xl font-extrabold tracking-tight text-ink">
          {{ isNew ? "Nouvel article" : "Modifier l'article" }}
        </h1>
      </div>
      <div class="flex flex-wrap gap-2">
        <AppButton label="Enregistrer le brouillon" icon="pi pi-save" variant="secondary" :loading="saving === 'draft'" @click="save('draft')" />
        <AppButton
          :label="status === 'published' ? 'Mettre à jour' : 'Publier'"
          icon="pi pi-send"
          variant="gradient"
          :loading="saving === 'published'"
          @click="save('published')"
        />
      </div>
    </div>

    <div v-if="loading" class="flex flex-col gap-4">
      <Skeleton height="16rem" border-radius="1.25rem" />
      <Skeleton height="24rem" border-radius="1.25rem" />
    </div>

    <div v-else class="grid grid-cols-1 gap-5 xl:grid-cols-[minmax(0,1fr)_20rem]">
      <div class="flex min-w-0 flex-col gap-5">
        <ArticleSeoFields v-model:form="form" />
        <ArticleMarkdownEditor v-model="contentMd" />
      </div>
      <div class="flex flex-col gap-5">
        <ArticleSettingsPanel v-model:form="form" />
        <p v-if="status === 'published' && savedSlug" class="text-sm">
          <a :href="`/blog/${savedSlug}`" target="_blank" class="font-semibold text-primary underline">Voir l'article publié</a>
        </p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { ArticleCreate } from "#shared/api/models/ArticleCreate";
import type { ArticleUpdate } from "#shared/api/models/ArticleUpdate";
import ArticleMarkdownEditor from "~/components/blog/admin/ArticleMarkdownEditor.vue";
import ArticleSeoFields from "~/components/blog/admin/ArticleSeoFields.vue";
import ArticleSettingsPanel from "~/components/blog/admin/ArticleSettingsPanel.vue";

definePageMeta({ layout: "admin", middleware: "admin" });

const route = useRoute();
const toast = useToast();
const { getOne, create, update } = useBlogAdmin();

const articleId = computed(() => String(route.params.id));
const isNew = computed(() => articleId.value === "nouveau");

const loading = ref(!isNew.value);
const saving = ref<"draft" | "published" | null>(null);
const status = ref<"draft" | "published">("draft");
const savedSlug = ref<string | null>(null);

const form = ref<ArticleUpdate>({
  title: "",
  slug: "",
  seo_title: "",
  meta_description: "",
  excerpt: "",
  focus_keyword: "",
  theme: "ecrit",
  is_pillar: false,
  cover_image_url: "",
  cover_alt: "",
  author_name: "Équipe OCanada",
});
const contentMd = ref("");

onMounted(async () => {
  if (isNew.value) return;
  try {
    const article = (await getOne(articleId.value)).data;
    if (!article) throw new Error();
    form.value = {
      title: article.title,
      slug: article.slug,
      seo_title: article.seo_title,
      meta_description: article.meta_description,
      excerpt: article.excerpt,
      focus_keyword: article.focus_keyword ?? "",
      theme: article.theme as ArticleUpdate["theme"],
      is_pillar: article.is_pillar,
      cover_image_url: article.cover_image_url ?? "",
      cover_alt: article.cover_alt ?? "",
      author_name: article.author_name,
    };
    contentMd.value = article.content_md;
    status.value = article.status === "published" ? "published" : "draft";
    savedSlug.value = article.slug;
  } catch {
    toast.add({ severity: "error", summary: "Article introuvable", life: 3000 });
    navigateTo("/admin/blog");
  } finally {
    loading.value = false;
  }
});

async function save(target: "draft" | "published") {
  saving.value = target;
  // Champs vides envoyés comme null (valeurs facultatives côté backend)
  const payload = {
    ...form.value,
    slug: form.value.slug || null,
    focus_keyword: form.value.focus_keyword || null,
    cover_image_url: form.value.cover_image_url || null,
    cover_alt: form.value.cover_alt || null,
    content_md: contentMd.value,
    status: target,
  };
  try {
    const res = isNew.value
      ? await create(payload as ArticleCreate)
      : await update(articleId.value, payload);
    const saved = res.data;
    status.value = target;
    savedSlug.value = saved?.slug ?? null;
    if (saved?.slug) form.value.slug = saved.slug;
    toast.add({
      severity: "success",
      summary: target === "published" ? "Article publié" : "Brouillon enregistré",
      life: 3000,
    });
    if (isNew.value && saved?.id) navigateTo(`/admin/blog/${saved.id}`, { replace: true });
  } catch (err: any) {
    const detail = err?.data?.message ?? err?.data?.detail;
    toast.add({
      severity: "error",
      summary: "Enregistrement impossible",
      detail: typeof detail === "string" ? detail : "Vérifiez le titre, le title SEO (5 caractères minimum) et la meta description (50 minimum).",
      life: 5000,
    });
  } finally {
    saving.value = null;
  }
}

useHead({ title: "Article | Admin OCanada" });
</script>
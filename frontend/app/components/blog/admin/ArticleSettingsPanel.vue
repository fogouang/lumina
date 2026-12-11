<template>
  <section class="flex flex-col gap-4 rounded-card border border-line bg-card p-5 shadow-soft">
    <h2 class="font-heading text-sm font-bold text-ink">Réglages</h2>

    <div class="flex flex-col gap-1.5">
      <label for="article-theme" class="text-sm font-semibold text-ink">Thème</label>
      <Select
        v-model="form.theme"
        input-id="article-theme"
        :options="[...BLOG_THEMES]"
        option-label="label"
        option-value="value"
        placeholder="Choisir un thème"
        fluid
      />
    </div>

    <div class="flex items-center justify-between gap-3 rounded-2xl border border-line bg-card-2/50 px-4 py-3">
      <div>
        <label for="article-pillar" class="text-sm font-semibold text-ink">Page principale du thème</label>
        <p class="text-xs text-muted">Les autres articles du thème renverront vers elle.</p>
      </div>
      <ToggleSwitch v-model="isPillar" input-id="article-pillar" />
    </div>

    <div class="flex flex-col gap-1.5">
      <span class="text-sm font-semibold text-ink">Image de couverture</span>
      <ArticleCoverUpload v-model:url="form.cover_image_url" />
    </div>

    <div class="flex flex-col gap-1.5">
      <label for="article-cover-alt" class="text-sm font-semibold text-ink">Description de l'image (alt)</label>
      <InputText id="article-cover-alt" v-model="form.cover_alt" placeholder="Ce que montre l'image" fluid />
    </div>

    <div class="flex flex-col gap-1.5">
      <label for="article-author" class="text-sm font-semibold text-ink">Auteur affiché</label>
      <InputText id="article-author" v-model="form.author_name" fluid />
    </div>
  </section>
</template>

<script setup lang="ts">
import type { ArticleUpdate } from "#shared/api/models/ArticleUpdate";
import ArticleCoverUpload from "~/components/blog/admin/ArticleCoverUpload.vue";
import { BLOG_THEMES } from "~/utils/blogThemes";

const form = defineModel<ArticleUpdate>("form", { required: true });

// ToggleSwitch n'accepte pas null : on le ramène toujours à true ou false
const isPillar = computed({
  get: () => !!form.value.is_pillar,
  set: (value: boolean) => {
    form.value.is_pillar = value;
  },
});
</script>
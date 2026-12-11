<template>
  <section class="flex flex-col gap-4 rounded-card border border-line bg-card p-5 shadow-soft">
    <h2 class="font-heading text-sm font-bold text-ink">Titre et référencement</h2>

    <div class="flex flex-col gap-1.5">
      <label for="article-title" class="text-sm font-semibold text-ink">Titre de l'article (H1)</label>
      <InputText id="article-title" v-model="form.title" placeholder="Expression écrite TCF Canada : pourquoi vous bloquez à 13/20" fluid />
    </div>

    <div class="flex flex-col gap-1.5">
      <div class="flex items-center justify-between gap-2">
        <label for="article-seo-title" class="text-sm font-semibold text-ink">Title SEO (onglet et Google)</label>
        <CharCounter :value="form.seo_title" :max="60" />
      </div>
      <InputText id="article-seo-title" v-model="form.seo_title" placeholder="60 caractères maximum, mot-clé au début" fluid />
    </div>

    <div class="flex flex-col gap-1.5">
      <div class="flex items-center justify-between gap-2">
        <label for="article-meta" class="text-sm font-semibold text-ink">Meta description</label>
        <CharCounter :value="form.meta_description" :min="140" :max="155" />
      </div>
      <Textarea id="article-meta" v-model="form.meta_description" rows="3" auto-resize fluid placeholder="140 à 155 caractères qui donnent envie de cliquer" />
    </div>

    <div class="grid grid-cols-1 gap-3 sm:grid-cols-2">
      <div class="flex flex-col gap-1.5">
        <label for="article-keyword" class="text-sm font-semibold text-ink">Mot-clé principal</label>
        <InputText id="article-keyword" v-model="form.focus_keyword" placeholder="expression écrite tcf canada" fluid />
      </div>
      <div class="flex flex-col gap-1.5">
        <label for="article-slug" class="text-sm font-semibold text-ink">Adresse</label>
        <IconField>
          <InputIcon class="text-xs text-faint">/blog/</InputIcon>
          <InputText id="article-slug" v-model="form.slug" placeholder="générée depuis le titre" fluid class="pl-14" />
        </IconField>
      </div>
    </div>

    <ul v-if="form.focus_keyword" class="flex flex-wrap gap-2 text-xs">
      <li v-for="check in keywordChecks" :key="check.label" class="inline-flex items-center gap-1 rounded-full px-2.5 py-1 font-semibold" :class="check.ok ? 'bg-emerald-100 text-emerald-700 dark:bg-emerald-500/15 dark:text-emerald-300' : 'bg-card-2 text-muted'">
        <i :class="check.ok ? 'pi pi-check' : 'pi pi-times'" class="text-[0.6rem]" />
        {{ check.label }}
      </li>
    </ul>

    <div class="flex flex-col gap-1.5">
      <div class="flex items-center justify-between gap-2">
        <label for="article-excerpt" class="text-sm font-semibold text-ink">Résumé (cartes et sous le titre)</label>
        <CharCounter :value="form.excerpt" :max="300" />
      </div>
      <Textarea id="article-excerpt" v-model="form.excerpt" rows="2" auto-resize fluid />
    </div>
  </section>
</template>

<script setup lang="ts">
import type { ArticleUpdate } from "#shared/api/models/ArticleUpdate";
import CharCounter from "~/components/blog/admin/CharCounter.vue";

const form = defineModel<ArticleUpdate>("form", { required: true });

// Le mot-clé doit apparaître là où Google le regarde
const keywordChecks = computed(() => {
  const keyword = (form.value.focus_keyword ?? "").toLowerCase().trim();
  const has = (text: string | null | undefined) => !!keyword && (text ?? "").toLowerCase().includes(keyword);
  return [
    { label: "Dans le titre", ok: has(form.value.title) },
    { label: "Dans le title SEO", ok: has(form.value.seo_title) },
    { label: "Dans la meta description", ok: has(form.value.meta_description) },
    { label: "Dans le texte", ok: has(form.value.content_md) },
  ];
});
</script>
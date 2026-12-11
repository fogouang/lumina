<template>
  <section v-if="pillar || articles.length" class="mt-12 flex flex-col gap-6">
    <NuxtLink
      v-if="pillar"
      :to="`/blog/${pillar.slug}`"
      class="flex items-center gap-4 rounded-card border border-primary/20 bg-primary/5 p-5 transition-colors hover:bg-primary/10"
    >
      <span
        class="grid size-11 shrink-0 place-items-center rounded-leaf brand-gradient text-white"
      >
        <i class="pi pi-book" />
      </span>
      <div class="min-w-0">
        <p class="text-xs font-bold uppercase tracking-wider text-primary">
          Le guide complet
        </p>
        <p class="font-heading text-base font-bold text-ink">
          {{ pillar.title }}
        </p>
      </div>
      <i class="pi pi-arrow-right ml-auto shrink-0 text-primary" />
    </NuxtLink>

    <div v-if="articles.length">
      <h2 class="mb-4 font-heading text-lg font-extrabold text-ink sm:text-xl">
        À lire aussi
      </h2>
      <div class="grid grid-cols-1 gap-4 md:grid-cols-3">
        <BlogArticleCard v-for="a in articles" :key="a.slug" :article="a" />
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import type { ArticleListItem } from "#shared/api/models/ArticleListItem";
import BlogArticleCard from "~/components/blog/BlogArticleCard.vue";

defineProps<{
  articles: ArticleListItem[];
  pillar?: ArticleListItem | null;
}>();
</script>

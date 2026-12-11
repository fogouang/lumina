<template>
  <header class="border-b border-line bg-linear-to-b from-primary/[0.06] to-transparent">
    <div class="mx-auto w-full max-w-6xl px-4 pb-8 pt-24 sm:px-6 sm:pb-10 lg:pt-28">
      <nav aria-label="Fil d'Ariane" class="mb-6 flex flex-wrap items-center gap-1.5 text-sm text-muted">
        <NuxtLink to="/" class="hover:text-primary">Accueil</NuxtLink>
        <i class="pi pi-angle-right text-[0.6rem] text-faint" />
        <NuxtLink to="/blog" class="hover:text-primary">Blog</NuxtLink>
        <i class="pi pi-angle-right text-[0.6rem] text-faint" />
        <NuxtLink :to="{ path: '/blog', query: { theme: article.theme } }" class="hover:text-primary">
          {{ blogThemeLabel(article.theme) }}
        </NuxtLink>
      </nav>

      <div class="max-w-3xl">
        <span class="mb-4 inline-flex items-center gap-1.5 rounded-full bg-primary/10 px-3 py-1 text-xs font-bold text-primary">
          <i :class="[blogThemeIcon(article.theme), 'text-[0.65rem]']" />
          {{ blogThemeLabel(article.theme) }}
        </span>

        <h1 class="font-heading text-[1.6rem] font-extrabold leading-tight tracking-tight text-ink sm:text-4xl lg:text-[2.6rem] lg:leading-[1.15]">
          {{ article.title }}
        </h1>

        <p v-if="article.excerpt" class="mt-3 text-base leading-relaxed text-muted sm:mt-4 sm:text-lg">{{ article.excerpt }}</p>

        <div class="mt-6 flex flex-wrap items-center justify-between gap-4">
          <div class="flex items-center gap-3">
            <span class="grid size-10 shrink-0 place-items-center rounded-full brand-gradient font-heading text-sm font-extrabold text-white">
              O
            </span>
            <div class="text-sm leading-tight">
              <p class="font-semibold text-ink">{{ article.author_name }}</p>
              <p class="mt-0.5 text-faint">
                Mis à jour le {{ formatBlogDate(article.updated_at) }} · {{ article.reading_minutes }} min de lecture
              </p>
            </div>
          </div>
          <BlogShare :url="url" :title="article.title" />
        </div>
      </div>
    </div>
  </header>
</template>

<script setup lang="ts">
import type { ArticleDetail } from "#shared/api/models/ArticleDetail";
import BlogShare from "~/components/blog/BlogShare.vue";
import { blogThemeIcon, blogThemeLabel, formatBlogDate } from "~/utils/blogThemes";

defineProps<{
  article: ArticleDetail;
  url: string;
}>();
</script>
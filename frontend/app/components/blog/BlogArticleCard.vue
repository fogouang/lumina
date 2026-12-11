<template>
  <NuxtLink
    :to="`/blog/${article.slug}`"
    class="group flex flex-col overflow-hidden rounded-card border border-line bg-card shadow-soft transition-all duration-300 ease-spring hover:-translate-y-0.5 hover:shadow-lift"
  >
    <img
      v-if="article.cover_image_url"
      :src="article.cover_image_url"
      :alt="article.cover_alt ?? article.title"
      loading="lazy"
      class="aspect-[16/9] w-full object-cover"
    />
    <div v-else class="brand-gradient grid aspect-[16/9] w-full place-items-center text-white">
      <i :class="[blogThemeIcon(article.theme), 'text-4xl opacity-80']" />
    </div>

    <div class="flex flex-1 flex-col gap-2 p-5">
      <span class="inline-flex w-fit items-center gap-1.5 rounded-full bg-primary/10 px-2.5 py-0.5 text-xs font-bold text-primary">
        <i :class="[blogThemeIcon(article.theme), 'text-[0.65rem]']" />
        {{ blogThemeLabel(article.theme) }}
      </span>
      <h3 class="font-heading text-lg font-bold leading-snug text-ink group-hover:text-primary">{{ article.title }}</h3>
      <p class="line-clamp-3 text-sm leading-relaxed text-muted">{{ article.excerpt }}</p>
      <p class="mt-auto flex items-center gap-3 pt-2 text-xs text-faint">
        <span>{{ formatBlogDate(article.published_at) }}</span>
        <span class="inline-flex items-center gap-1"><i class="pi pi-clock text-[0.65rem]" /> {{ article.reading_minutes }} min</span>
      </p>
    </div>
  </NuxtLink>
</template>

<script setup lang="ts">
import type { ArticleListItem } from "#shared/api/models/ArticleListItem";
import { blogThemeIcon, blogThemeLabel, formatBlogDate } from "~/utils/blogThemes";

defineProps<{ article: ArticleListItem }>();
</script>
<template>
  <div>
    <template v-for="(part, i) in parts" :key="i">
      <!-- Les styles ne visent que le texte de l'article, jamais le bouton d'inscription -->
      <div class="article-body" v-html="part" />
      <BlogCta v-if="i < parts.length - 1" variant="inline" />
    </template>
  </div>
</template>

<script setup lang="ts">
import BlogCta from "~/components/blog/BlogCta.vue";

defineProps<{ parts: string[] }>();
</script>

<style scoped>
@reference "~/assets/css/main.css";

.article-body :deep(h2) {
  @apply mt-8 mb-3 scroll-mt-24 font-heading text-xl font-extrabold leading-snug tracking-tight text-ink sm:mt-10 sm:text-2xl;
}
.article-body :deep(h3) {
  @apply mt-6 mb-2 scroll-mt-24 font-heading text-base font-bold leading-snug text-ink sm:mt-7 sm:text-lg;
}
.article-body :deep(p) {
  @apply mb-4 text-base leading-relaxed text-ink sm:text-[1.0625rem];
}
.article-body :deep(ul) {
  @apply mb-4 list-disc space-y-1.5 pl-5 text-base text-ink sm:pl-6 sm:text-[1.0625rem];
}
.article-body :deep(ol) {
  @apply mb-4 list-decimal space-y-1.5 pl-5 text-base text-ink sm:pl-6 sm:text-[1.0625rem];
}
.article-body :deep(a) {
  @apply font-semibold text-primary underline underline-offset-2;
}
.article-body :deep(strong) {
  @apply font-bold text-ink;
}
.article-body :deep(blockquote) {
  @apply my-6 border-l-4 border-primary/30 pl-4 italic text-muted;
}
.article-body :deep(table) {
  @apply my-6 w-full border-collapse text-sm;
}
.article-body :deep(th) {
  @apply border-b-2 border-line bg-card-2 px-3 py-2 text-left font-bold text-ink;
}
.article-body :deep(td) {
  @apply border-b border-line px-3 py-2 text-ink;
}
.article-body :deep(img) {
  @apply my-6 rounded-2xl;
}
.article-body :deep(.callout) {
  @apply my-6 rounded-2xl border p-4;
}
.article-body :deep(.callout p) {
  @apply mb-0 text-[0.9375rem];
}
.article-body :deep(.callout-title) {
  @apply mb-1 font-heading text-xs font-extrabold uppercase tracking-wider;
}
.article-body :deep(.callout-example) {
  @apply border-primary/20 bg-primary/5;
}
.article-body :deep(.callout-example .callout-title) {
  @apply text-primary;
}
.article-body :deep(.callout-trap) {
  @apply border-red-200 bg-red-50 dark:border-red-500/25 dark:bg-red-500/10;
}
.article-body :deep(.callout-trap .callout-title) {
  @apply text-red-700 dark:text-red-300;
}
.article-body :deep(.callout-tip) {
  @apply border-accent-200 bg-accent-50 dark:border-accent-500/25 dark:bg-accent-500/10;
}
.article-body :deep(.callout-tip .callout-title) {
  @apply text-accent-800 dark:text-accent-300;
}
.article-body :deep(.fault) {
  @apply rounded-md bg-card-2 px-1 py-0.5;
}
.article-body :deep(.fault del) {
  @apply text-red-600 decoration-red-400 dark:text-red-400;
}
.article-body :deep(.fault ins) {
  @apply font-semibold text-emerald-700 no-underline dark:text-emerald-400;
}
.article-body :deep(.fault small) {
  @apply ml-1 rounded-full bg-primary/10 px-1.5 py-0.5 text-[0.7rem] font-bold text-primary;
}
</style>
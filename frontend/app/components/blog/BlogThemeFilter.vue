<template>
  <nav aria-label="Thèmes du blog" class="flex flex-wrap gap-2">
    <NuxtLink
      v-for="item in items"
      :key="item.value ?? 'all'"
      :to="item.value ? { path: '/blog', query: { theme: item.value } } : '/blog'"
      class="inline-flex items-center gap-1.5 rounded-full border px-4 py-2 text-sm font-semibold transition-colors"
      :class="
        active === item.value
          ? 'border-transparent brand-gradient text-white shadow-brand'
          : 'border-line bg-card text-muted hover:border-primary/30 hover:text-ink'
      "
    >
      <i v-if="item.icon" :class="[item.icon, 'text-xs']" />
      {{ item.label }}
    </NuxtLink>
  </nav>
</template>

<script setup lang="ts">
defineProps<{ active: string | null }>();

const items = [{ value: null, label: "Tous les articles", icon: "" }, ...BLOG_THEMES];
</script>
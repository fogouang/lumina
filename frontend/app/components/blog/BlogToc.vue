<template>
  <nav v-if="items.length" aria-label="Sommaire" class="rounded-card border border-line bg-card p-4 shadow-soft">
    <p class="mb-3 text-[0.65rem] font-bold uppercase tracking-widest text-faint">Sommaire</p>
    <ol class="flex flex-col">
      <li v-for="item in items" :key="item.id">
        <a
          :href="`#${item.id}`"
          class="block border-l-2 py-1.5 pl-3 text-sm leading-snug transition-colors"
          :class="activeId === item.id ? 'border-primary font-semibold text-primary' : 'border-line text-muted hover:text-ink'"
        >
          {{ item.text }}
        </a>
      </li>
    </ol>
  </nav>
</template>

<script setup lang="ts">
const props = defineProps<{ items: { id: string; text: string }[] }>();

const activeId = ref<string | null>(props.items[0]?.id ?? null);
let observer: IntersectionObserver | null = null;

// Surligne la section en cours de lecture
onMounted(() => {
  observer = new IntersectionObserver(
    (entries) => {
      const visible = entries.filter((e) => e.isIntersecting);
      if (visible.length) activeId.value = visible[0]!.target.id;
    },
    { rootMargin: "-15% 0px -70% 0px" },
  );
  for (const item of props.items) {
    const el = document.getElementById(item.id);
    if (el) observer.observe(el);
  }
});

onBeforeUnmount(() => observer?.disconnect());
</script>
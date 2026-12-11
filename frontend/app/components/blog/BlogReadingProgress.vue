<template>
  <div class="pointer-events-none fixed inset-x-0 top-0 z-[60] h-1" aria-hidden="true">
    <div class="h-full brand-gradient transition-[width] duration-100 ease-out" :style="{ width: `${progress}%` }" />
  </div>
</template>

<script setup lang="ts">
const progress = ref(0);

function update() {
  const max = document.documentElement.scrollHeight - window.innerHeight;
  progress.value = max > 0 ? Math.min(100, Math.max(0, (window.scrollY / max) * 100)) : 0;
}

onMounted(() => {
  update();
  window.addEventListener("scroll", update, { passive: true });
  window.addEventListener("resize", update, { passive: true });
});

onBeforeUnmount(() => {
  window.removeEventListener("scroll", update);
  window.removeEventListener("resize", update);
});
</script>
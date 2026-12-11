<template>
  <div class="flex items-center gap-2">
    <span class="mr-1 text-xs font-semibold text-faint">Partager</span>
    <a
      :href="whatsappUrl"
      target="_blank"
      rel="noopener"
      aria-label="Partager sur WhatsApp"
      class="grid size-9 place-items-center rounded-full bg-[#25D366] text-white transition-transform hover:scale-105"
      data-umami-event="blog_share"
      data-umami-event-network="whatsapp"
    >
      <i class="pi pi-whatsapp" />
    </a>
    <a
      :href="facebookUrl"
      target="_blank"
      rel="noopener"
      aria-label="Partager sur Facebook"
      class="grid size-9 place-items-center rounded-full bg-[#1877F2] text-white transition-transform hover:scale-105"
      data-umami-event="blog_share"
      data-umami-event-network="facebook"
    >
      <i class="pi pi-facebook" />
    </a>
    <button
      type="button"
      :aria-label="copied ? 'Lien copié' : 'Copier le lien'"
      class="grid size-9 place-items-center rounded-full border border-line bg-card text-muted transition-colors hover:border-primary/40 hover:text-primary"
      data-umami-event="blog_share"
      data-umami-event-network="copy"
      @click="copyLink"
    >
      <i :class="copied ? 'pi pi-check text-emerald-600' : 'pi pi-link'" />
    </button>
  </div>
</template>

<script setup lang="ts">
const props = defineProps<{ url: string; title: string }>();

const whatsappUrl = computed(() => `https://wa.me/?text=${encodeURIComponent(`${props.title} ${props.url}`)}`);
const facebookUrl = computed(() => `https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(props.url)}`);

const copied = ref(false);

async function copyLink() {
  try {
    await navigator.clipboard.writeText(props.url);
    copied.value = true;
    setTimeout(() => (copied.value = false), 2000);
  } catch {
    /* presse-papiers indisponible (navigateur ancien ou page non sécurisée) */
  }
}
</script>
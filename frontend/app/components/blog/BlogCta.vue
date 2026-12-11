<template>
  <aside
    class="my-8 flex flex-col gap-4 rounded-card p-5 sm:flex-row sm:items-center sm:p-6"
    :class="
      variant === 'final'
        ? 'featured-panel text-white shadow-brand'
        : 'border border-primary/20 bg-primary/5'
    "
  >
    <div class="relative z-10 min-w-0 flex-1">
      <p
        class="font-heading text-base font-extrabold sm:text-lg"
        :class="variant === 'final' ? 'text-white' : 'text-ink'"
      >
        Découvrez vos fautes, une par une
      </p>
      <p
        class="mt-1 text-sm leading-relaxed"
        :class="variant === 'final' ? 'text-white/80' : 'text-muted'"
      >
        Créez votre compte gratuit : 3 sujets d'expression écrite corrigés, avec
        chaque faute expliquée et la règle à retenir.
      </p>
    </div>
    <AppCta
      to="/register"
      label="Créer mon compte gratuit"
      icon="pi pi-arrow-right"
      size="md"
      :variant="variant === 'final' ? 'light' : 'gradient'"
      class="relative z-10 shrink-0"
      data-umami-event="blog_cta"
      :data-umami-event-position="variant"
    />
  </aside>
</template>

<script setup lang="ts">
defineProps<{ variant: "inline" | "final" }>();
</script>

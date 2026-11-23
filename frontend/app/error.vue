<template>
  <div
    class="relative flex min-h-screen items-center justify-center overflow-hidden bg-canvas px-4 py-16 text-ink"
  >
   

    <div
      class="relative mx-auto flex w-full max-w-xl flex-col items-center text-center"
    >
      <!-- Logo -->
      <NuxtLink
        to="/"
        class="mb-10 flex items-center gap-3"
        @click.prevent="goTo('/')"
      >
        <span
          class="brand-gradient flex size-10 items-center justify-center rounded-leaf font-heading text-lg font-bold text-white shadow-brand"
        >
          {{ site.name.charAt(0) }}
        </span>
        <span class="font-heading text-xl font-bold text-ink">{{
          site.name
        }}</span>
      </NuxtLink>

      <!-- Code -->
      <p
        class="brand-gradient bg-clip-text font-heading text-[clamp(5rem,18vw,9rem)] font-extrabold leading-none tracking-tight text-transparent"
      >
        {{ is404 ? "404" : statusCode }}
      </p>

      <h1
        class="mt-4 font-heading text-2xl font-extrabold tracking-tight text-ink sm:text-3xl"
      >
        {{ is404 ? "Page introuvable" : "Une erreur est survenue" }}
      </h1>
      <p class="mt-3 max-w-md leading-relaxed text-muted">
        <template v-if="is404">
          La page que vous cherchez n'existe pas ou a été déplacée. Pas
          d'inquiétude, votre préparation continue juste à côté.
        </template>
        <template v-else>
          Un problème technique nous empêche d'afficher cette page. Réessayez
          dans un instant.
        </template>
      </p>

      <!-- Actions -->
      <div
        class="mt-8 flex w-full flex-col justify-center gap-3 sm:w-auto sm:flex-row"
      >
        <AppButton
          v-if="!is404"
          label="Réessayer"
          icon="pi pi-refresh"
          variant="gradient"
          @click="retry"
        />
        <AppButton
          :label="auth.isAuthenticated ? 'Mon espace' : 'Retour à l\'accueil'"
          :icon="auth.isAuthenticated ? 'pi pi-user' : 'pi pi-home'"
          :variant="is404 ? 'gradient' : 'secondary'"
          @click="goTo(auth.isAuthenticated ? '/mon-compte' : '/')"
        />
        <AppButton
          v-if="auth.isAuthenticated"
          label="Accueil"
          icon="pi pi-home"
          variant="ghost"
          @click="goTo('/')"
        />
      </div>

      <!-- Raccourcis -->
      <div
        v-if="is404"
        class="mt-12 w-full rounded-card border border-line bg-card p-5 shadow-soft"
      >
        <p
          class="mb-4 text-xs font-semibold uppercase tracking-widest text-faint"
        >
          Vous cherchiez peut-être
        </p>
        <div class="grid grid-cols-2 gap-2 sm:grid-cols-4">
          <button
            v-for="link in shortcuts"
            :key="link.to"
            type="button"
            class="flex flex-col items-center gap-2 rounded-2xl border border-line bg-canvas p-3 text-sm font-semibold text-ink transition-all duration-200 hover:-translate-y-0.5 hover:border-primary/30 hover:text-primary"
            @click="goTo(link.to)"
          >
            <span
              class="grid size-9 place-items-center rounded-leaf bg-primary/10 text-primary"
            >
              <i :class="link.icon" />
            </span>
            {{ link.label }}
          </button>
        </div>
      </div>

      <p class="mt-8 text-sm text-faint">
        Un souci persiste ?
        <button
          type="button"
          class="font-semibold text-primary hover:underline"
          @click="goTo('/contact')"
        >
          Contactez le support
        </button>
      </p>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { NuxtError } from "#app";
import { site } from "~/config/site";

const props = defineProps<{ error: NuxtError }>();

const auth = useAuthStore();

const statusCode = computed(() => props.error?.statusCode ?? 500);
const is404 = computed(() => statusCode.value === 404);

const shortcuts = [
  {
    label: "Compréhension écrite",
    to: "/epreuve/comprehension-ecrite/series",
    icon: "pi pi-book",
  },
  {
    label: "Compréhension orale",
    to: "/epreuve/comprehension-orale/series",
    icon: "pi pi-headphones",
  },
  {
    label: "Expression écrite",
    to: "/simulateur/expression-ecrite",
    icon: "pi pi-pen-to-square",
  },
  { label: "Tarifs", to: "/tarifs", icon: "pi pi-tag" },
];

// clearError efface l'erreur avant de naviguer : sinon la page d'erreur resterait affichée
function goTo(path: string) {
  clearError({ redirect: path });
}

function retry() {
  clearError();
  window.location.reload();
}

useHead({
  title: computed(() =>
    is404.value ? `Page introuvable | ${site.name}` : `Erreur | ${site.name}`,
  ),
});
</script>

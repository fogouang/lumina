<!-- Carte « Installer l'application » : visible seulement quand le navigateur propose l'installation
     (Chrome / Edge / Android) et que l'app n'est pas déjà installée. -->
<template>
  <ClientOnly>
    <button
      v-if="canInstall"
      type="button"
      class="group mb-2 flex w-full items-center gap-3 rounded-2xl border border-primary-200 bg-primary-50 p-3 text-left transition-colors hover:bg-primary-100 dark:border-primary-900 dark:bg-primary-950 dark:hover:bg-primary-900"
      @click="install"
    >
      <span class="brand-gradient grid size-9 shrink-0 place-items-center rounded-xl text-white">
        <i class="pi pi-download" />
      </span>
      <span class="min-w-0 flex-1">
        <span class="block text-sm font-semibold text-primary-900 dark:text-primary-100">
          Installer l'application
        </span>
        <span class="block truncate text-xs text-primary-700 dark:text-primary-300">
          OCanada sur votre écran d'accueil
        </span>
      </span>
      <i class="pi pi-arrow-right text-xs text-primary-700 transition-transform group-hover:translate-x-0.5 dark:text-primary-300" />
    </button>
  </ClientOnly>
</template>

<script setup lang="ts">
const { $pwa } = useNuxtApp();

const canInstall = computed(() => Boolean($pwa?.showInstallPrompt && !$pwa?.isPWAInstalled));

async function install() {
  await $pwa?.install();
}
</script>
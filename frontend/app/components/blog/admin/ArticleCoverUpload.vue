<template>
  <div>
    <!-- Image déjà choisie -->
    <div v-if="url" class="relative overflow-hidden rounded-2xl border border-line">
      <img :src="url" alt="Aperçu de la couverture" class="aspect-[16/9] w-full object-cover" />
      <div class="absolute inset-x-0 bottom-0 flex justify-end gap-2 bg-linear-to-t from-black/60 to-transparent p-2.5">
        <button
          type="button"
          class="rounded-lg bg-white/90 px-3 py-1.5 text-xs font-semibold text-ink hover:bg-white"
          :disabled="uploading"
          @click="pick"
        >
          <i :class="uploading ? 'pi pi-spin pi-spinner' : 'pi pi-refresh'" class="mr-1 text-[0.65rem]" /> Remplacer
        </button>
        <button
          type="button"
          class="rounded-lg bg-white/90 px-3 py-1.5 text-xs font-semibold text-red-600 hover:bg-white"
          @click="url = null"
        >
          <i class="pi pi-trash mr-1 text-[0.65rem]" /> Retirer
        </button>
      </div>
    </div>

    <!-- Zone de dépôt -->
    <button
      v-else
      type="button"
      class="flex w-full flex-col items-center gap-2 rounded-2xl border-2 border-dashed px-4 py-8 text-center transition-colors"
      :class="dragging ? 'border-primary bg-primary/5' : 'border-line bg-card-2/40 hover:border-primary/40'"
      :disabled="uploading"
      @click="pick"
      @dragover.prevent="dragging = true"
      @dragleave.prevent="dragging = false"
      @drop.prevent="onDrop"
    >
      <span class="grid size-11 place-items-center rounded-leaf bg-primary/10 text-primary">
        <i :class="uploading ? 'pi pi-spin pi-spinner' : 'pi pi-image'" />
      </span>
      <span class="text-sm font-semibold text-ink">{{ uploading ? "Envoi en cours…" : "Choisir une image" }}</span>
      <span class="text-xs text-muted">ou la glisser ici · JPG, PNG ou WebP, 10 Mo maximum</span>
    </button>

    <input ref="inputRef" type="file" accept="image/jpeg,image/png,image/webp" class="hidden" @change="onChange" />
  </div>
</template>

<script setup lang="ts">
const url = defineModel<string | null | undefined>("url");

const toast = useToast();
const { upload, uploading } = useBlogImageUpload();

const inputRef = ref<HTMLInputElement | null>(null);
const dragging = ref(false);

function pick() {
  inputRef.value?.click();
}

async function send(file: File | undefined) {
  if (!file) return;
  try {
    url.value = await upload(file);
  } catch (err: any) {
    const detail = err?.data?.message ?? err?.data?.detail;
    toast.add({
      severity: "error",
      summary: "Envoi impossible",
      detail: typeof detail === "string" ? detail : "Vérifiez le format et la taille de l'image.",
      life: 4000,
    });
  }
}

function onChange(event: Event) {
  const input = event.target as HTMLInputElement;
  send(input.files?.[0]);
  input.value = ""; // permet de renvoyer le même fichier
}

function onDrop(event: DragEvent) {
  dragging.value = false;
  send(event.dataTransfer?.files?.[0]);
}
</script>
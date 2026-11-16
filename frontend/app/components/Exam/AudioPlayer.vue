<template>
  <div class="rounded-2xl border border-line bg-card p-4 shadow-soft">
    <div class="flex items-center gap-4">
      <button
        type="button"
        :aria-label="isPlaying ? 'Mettre en pause' : 'Lancer l\'audio'"
        class="brand-gradient grid size-12 shrink-0 place-items-center rounded-full text-white shadow-brand transition-transform duration-200 ease-spring hover:scale-105 active:scale-95"
        @click="togglePlay"
      >
        <i
          v-if="isLoading && isPlaying"
          class="pi pi-spin pi-spinner text-lg"
        />
        <i
          v-else
          :class="[isPlaying ? 'pi pi-pause' : 'pi pi-play translate-x-px', 'text-lg']"
        />
      </button>

      <div class="min-w-0 flex-1">
        <div class="flex items-center gap-2 text-xs font-semibold text-muted">
          <i class="pi pi-headphones text-primary" />
          Extrait audio
          <span v-if="isPlaying && isLoading" class="ml-auto inline-flex items-center gap-1.5 text-faint">
            Chargement...
          </span>
          <span v-else-if="isPlaying" class="ml-auto inline-flex items-center gap-1.5 text-primary">
            <span class="size-1.5 animate-pulse rounded-full bg-primary" />
            Lecture en cours
          </span>
        </div>

        <div class="group mt-2 cursor-pointer py-2" @click="seek">
          <div class="relative h-1.5 rounded-full bg-card-2">
            <div class="brand-gradient absolute inset-y-0 left-0 rounded-full" :style="{ width: `${progress}%` }" />
            <div
              class="absolute top-1/2 size-3.5 -translate-x-1/2 -translate-y-1/2 rounded-full border-2 border-white bg-primary shadow-soft transition-transform duration-200 group-hover:scale-125"
              :style="{ left: `${progress}%` }"
            />
          </div>
        </div>

        <div class="flex justify-between font-mono text-xs tabular-nums text-faint">
          <span>{{ formatTime(currentTime) }}</span>
          <span>{{ formatTime(duration) }}</span>
        </div>
      </div>
    </div>

    <audio
      ref="audioEl"
      :src="fullSrc"
      preload="auto"
      @play="isPlaying = true"
      @playing="onPlaying"
      @pause="isPlaying = false"
      @ended="isPlaying = false"
      @waiting="isLoading = true"
      @canplay="isLoading = false"
      @timeupdate="onTimeUpdate"
      @loadedmetadata="onMetadata"
      @error="onError"
    />
  </div>
</template>

<script setup lang="ts">
const props = withDefaults(
  defineProps<{
    src: string;
    // Lecture automatique à l'arrivée sur la question (comme le jour de l'examen)
    autoplay?: boolean;
  }>(),
  { autoplay: false },
);

const { mediaUrl } = useMedia();
const fullSrc = computed(() => mediaUrl(props.src) ?? "");

const audioEl = ref<HTMLAudioElement | null>(null);
// L'état suit les événements réels du navigateur (play, pause, ended...)
const isPlaying = ref(false);
const isLoading = ref(false);
const currentTime = ref(0);
const duration = ref(0);
const progress = computed(() =>
  duration.value ? (currentTime.value / duration.value) * 100 : 0,
);

async function play() {
  const el = audioEl.value;
  if (!el) return;
  try {
    await el.play();
  } catch {
    // Lecture automatique refusée par le navigateur : l'élève clique sur lecture
    isPlaying.value = false;
    isLoading.value = false;
  }
}

function togglePlay() {
  const el = audioEl.value;
  if (!el) return;
  if (el.paused) play();
  else el.pause();
}

function onPlaying() {
  isPlaying.value = true;
  isLoading.value = false;
}

function onError() {
  console.error("Audio error:", audioEl.value?.error);
  isPlaying.value = false;
  isLoading.value = false;
}

function onTimeUpdate() {
  currentTime.value = audioEl.value?.currentTime ?? 0;
}

function onMetadata() {
  duration.value = audioEl.value?.duration ?? 0;
}

function seek(e: MouseEvent) {
  if (!audioEl.value || !duration.value) return;
  const rect = (e.currentTarget as HTMLElement).getBoundingClientRect();
  const ratio = (e.clientX - rect.left) / rect.width;
  audioEl.value.currentTime = ratio * duration.value;
}

function formatTime(s: number): string {
  const m = Math.floor(s / 60).toString().padStart(2, "0");
  const sec = Math.floor(s % 60).toString().padStart(2, "0");
  return `${m}:${sec}`;
}

onMounted(() => {
  if (props.autoplay) {
    isLoading.value = true;
    play();
  }
});

onBeforeUnmount(() => {
  audioEl.value?.pause();
});
</script>
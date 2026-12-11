<template>
  <section class="overflow-hidden rounded-card border border-line bg-card shadow-soft">
    <div class="flex flex-wrap items-center justify-between gap-2 border-b border-line px-4 py-2.5">
      <div class="inline-flex rounded-xl border border-line bg-card-2 p-0.5">
        <button
          v-for="tab in tabs"
          :key="tab.key"
          type="button"
          class="rounded-lg px-3 py-1 text-xs font-semibold transition-colors"
          :class="activeTab === tab.key ? 'brand-gradient text-white' : 'text-muted hover:text-ink'"
          @click="activeTab = tab.key"
        >
          {{ tab.label }}
        </button>
      </div>
      <span class="font-mono text-xs text-faint">{{ wordCount }} mots</span>
    </div>

    <template v-if="activeTab === 'write'">
      <div class="flex flex-wrap gap-1.5 border-b border-line bg-card-2/40 px-4 py-2">
        <button
          v-for="tool in TOOLS"
          :key="tool.label"
          v-tooltip.bottom="tool.hint"
          type="button"
          class="rounded-lg border border-line bg-card px-2.5 py-1 text-xs font-semibold text-ink transition-colors hover:border-primary/40 hover:text-primary"
          @click="insert(tool.snippet)"
        >
          {{ tool.label }}
        </button>
        <button
          v-tooltip.bottom="'Envoyer une image et l\'insérer à l\'emplacement du curseur'"
          type="button"
          class="inline-flex items-center gap-1 rounded-lg border border-line bg-card px-2.5 py-1 text-xs font-semibold text-ink transition-colors hover:border-primary/40 hover:text-primary"
          :disabled="uploading"
          @click="imageInputRef?.click()"
        >
          <i :class="uploading ? 'pi pi-spin pi-spinner' : 'pi pi-image'" class="text-[0.65rem]" />
          Image
        </button>
        <input ref="imageInputRef" type="file" accept="image/jpeg,image/png,image/webp" class="hidden" @change="onImage" />
      </div>
      <textarea
        ref="textareaRef"
        v-model="content"
        aria-label="Contenu de l'article en Markdown"
        class="min-h-[32rem] w-full resize-y bg-card p-4 font-mono text-sm leading-relaxed text-ink outline-none"
        placeholder="Rédigez l'article en Markdown…"
      />
    </template>

    <div v-else class="p-6">
      <BlogArticleContent :parts="preview.parts" />
    </div>
  </section>
</template>

<script setup lang="ts">
import BlogArticleContent from "~/components/blog/BlogArticleContent.vue";

const content = defineModel<string>({ default: "" });

const toast = useToast();
const { render } = useArticleMarkdown();
const { upload, uploading } = useBlogImageUpload();

const tabs = [
  { key: "write" as const, label: "Rédiger" },
  { key: "preview" as const, label: "Aperçu" },
];
const activeTab = ref<"write" | "preview">("write");
const textareaRef = ref<HTMLTextAreaElement | null>(null);
const imageInputRef = ref<HTMLInputElement | null>(null);

const TOOLS = [
  { label: "Titre H2", hint: "Section principale (apparaît dans le sommaire)", snippet: "\n\n## Titre de la section\n\n" },
  { label: "Titre H3", hint: "Sous-section", snippet: "\n\n### Sous-titre\n\n" },
  { label: "Gras", hint: "Mettre en gras", snippet: "**texte**" },
  { label: "Liste", hint: "Liste à puces", snippet: "\n- premier point\n- deuxième point\n" },
  { label: "Exemple", hint: "Encadré bleu", snippet: "\n\n> [!EXEMPLE] Votre exemple ici.\n\n" },
  { label: "Piège", hint: "Encadré rouge", snippet: "\n\n> [!PIEGE] Le piège à éviter.\n\n" },
  { label: "Astuce", hint: "Encadré jaune", snippet: "\n\n> [!ASTUCE] L'astuce à retenir.\n\n" },
  { label: "Faute annotée", hint: "Faute barrée, correction et notion", snippet: "{{je suis aller|je suis allé|Forme du participe passé}}" },
  { label: "Bouton inscription", hint: "Bouton d'inscription au milieu de l'article", snippet: "\n\n<!-- cta -->\n\n" },
];

const preview = computed(() => render(content.value));
const wordCount = computed(() => (content.value.trim() ? content.value.trim().split(/\s+/).length : 0));

// Insère l'élément à la position du curseur
function insert(snippet: string) {
  const el = textareaRef.value;
  const start = el?.selectionStart ?? content.value.length;
  const end = el?.selectionEnd ?? content.value.length;
  content.value = content.value.slice(0, start) + snippet + content.value.slice(end);
  nextTick(() => {
    el?.focus();
    el?.setSelectionRange(start + snippet.length, start + snippet.length);
  });
}

async function onImage(event: Event) {
  const input = event.target as HTMLInputElement;
  const file = input.files?.[0];
  input.value = "";
  if (!file) return;
  try {
    const url = await upload(file);
    // La description (alt) est à remplacer : elle compte pour le référencement des images
    insert(`\n\n![Décrivez ce que montre l'image](${url})\n\n`);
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
</script>
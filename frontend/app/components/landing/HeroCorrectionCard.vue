<!-- Mini aperçu d'une faute corrigée, affiché dans le hero (décoratif, contenu fixe) -->
<template>
  <div
    class="animate-float ml-auto max-w-sm rounded-[2rem_0.5rem] border border-white/20 bg-white/10 p-6 text-white shadow-lift backdrop-blur-md"
  >
    <div class="flex items-center justify-between">
      <span class="text-xs font-semibold uppercase tracking-widest text-white/60">Correction</span>
      <span class="rounded-full bg-accent-400 px-2.5 py-0.5 text-xs font-bold text-accent-950">Tâche 1</span>
    </div>

    <p class="mt-5 leading-relaxed text-white/85">
      Je vous écris pour vous inviter
      <span class="rounded bg-red-400/25 px-1 text-red-200 line-through decoration-red-300">a</span>
      <span class="rounded bg-green-400/25 px-1 font-semibold text-green-200">à</span>
      la fête surprise.
    </p>

    <div class="mt-5 rounded-2xl border border-white/15 bg-white/10 p-4">
      <span class="inline-flex items-center gap-1.5 rounded-full bg-white/15 px-2.5 py-1 text-xs font-semibold">
        <i class="pi pi-bookmark text-[0.7rem] text-accent-400" />
        Homophones : a / à
      </span>
      <p class="mt-3 text-sm leading-relaxed text-white/80">
        « a » sans accent est le verbe avoir. Ici, c'est la préposition : elle prend un accent grave.
      </p>
      <p class="mt-3 flex items-center gap-2 text-sm font-semibold text-accent-400">
        <i class="pi pi-book" />
        Revoir la leçon
      </p>
    </div>
  </div>
</template>
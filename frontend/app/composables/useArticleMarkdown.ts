import { Marked } from "marked";

/**
 * Transforme le Markdown d'un article en HTML, avec les ajouts du blog :
 *   > [!EXEMPLE] / [!PIEGE] / [!ASTUCE]   encadrés
 *   {{faute|correction|notion}}          faute annotée (signature OCanada)
 *   <!-- cta -->                         emplacement du bouton d'inscription
 * Renvoie les morceaux d'HTML (séparés par les CTA) et le sommaire (titres H2).
 * Le contenu est rédigé par l'admin uniquement : il est considéré comme sûr.
 */
const CALLOUTS: Record<string, { label: string; cls: string }> = {
  EXEMPLE: { label: "Exemple", cls: "callout-example" },
  PIEGE: { label: "Le piège", cls: "callout-trap" },
  ASTUCE: { label: "L'astuce", cls: "callout-tip" },
};

export const CTA_MARKER = "<!-- cta -->";

function slugifyHeading(text: string): string {
  return text
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/<[^>]+>/g, "")
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "");
}

function annotateFaults(md: string): string {
  return md.replace(/\{\{([^|}]+)\|([^|}]+)(?:\|([^}]+))?\}\}/g, (_m, wrong: string, right: string, notion?: string) => {
    const label = notion ? `<small>${notion.trim()}</small>` : "";
    return `<span class="fault"><del>${wrong.trim()}</del> <ins>${right.trim()}</ins>${label}</span>`;
  });
}

export function useArticleMarkdown() {
  function render(md: string) {
    const toc: { id: string; text: string }[] = [];
    const usedIds = new Set<string>();

    const marked = new Marked({
      gfm: true,
      renderer: {
        heading({ tokens, depth, text }) {
          const inner = this.parser.parseInline(tokens);
          if (depth !== 2 && depth !== 3) return `<h${depth}>${inner}</h${depth}>\n`;
          let id = slugifyHeading(text) || "section";
          while (usedIds.has(id)) id = `${id}-2`;
          usedIds.add(id);
          if (depth === 2) toc.push({ id, text: text.replace(/[*_`]/g, "") });
          return `<h${depth} id="${id}">${inner}</h${depth}>\n`;
        },
        blockquote({ tokens }) {
          const html = this.parser.parse(tokens);
          const match = html.match(/^<p>\[!(EXEMPLE|PIEGE|ASTUCE)\]\s*/);
          if (!match) return `<blockquote>${html}</blockquote>\n`;
          const callout = CALLOUTS[match[1]!]!;
          return `<aside class="callout ${callout.cls}"><p class="callout-title">${callout.label}</p><p>${html.slice(match[0].length)}</aside>\n`;
        },
      },
    });

    const parts = annotateFaults(md || "")
      .split(CTA_MARKER)
      .map((part) => marked.parse(part) as string);

    return { parts, toc };
  }

  return { render };
}
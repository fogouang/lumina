import type { SuccessResponse_FileUploadResponse_ } from "#shared/api/models/SuccessResponse_FileUploadResponse_";

/** Envoie une image du blog au backend (WebP optimisé) et renvoie son adresse. */
export function useBlogImageUpload() {
  const { post } = useApi();
  const uploading = ref(false);

  async function upload(file: File): Promise<string> {
    const body = new FormData();
    body.append("file", file);
    uploading.value = true;
    try {
      // En-têtes vides : le navigateur ajoute lui-même le Content-Type multipart
      const res = await post<SuccessResponse_FileUploadResponse_>("/v1/upload/blog-image", body, { headers: {} });
      const url = res.data?.url;
      if (!url) throw new Error("Adresse de l'image manquante");
      return url;
    } finally {
      uploading.value = false;
    }
  }

  return { upload, uploading };
}
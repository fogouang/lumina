<template>
  <Form
    v-slot="$form"
    :initial-values="initialValues"
    :resolver="resolver"
    class="flex flex-col gap-5"
    @submit="onSubmit"
  >
    <!-- Parrainage -->
    <div
      v-if="referralCode"
      class="flex items-center gap-3 rounded-2xl border border-accent-200 bg-accent-50 p-3.5 dark:border-accent-900 dark:bg-accent-950"
    >
      <span
        class="grid size-9 shrink-0 place-items-center rounded-[0.8rem_0.25rem] bg-accent-400 text-accent-950"
      >
        <i class="pi pi-gift text-sm" />
      </span>
      <p class="text-sm font-semibold text-accent-900 dark:text-accent-200">
        Vous avez été invité·e à rejoindre {{ site.name }}.
      </p>
    </div>

    <!-- Prénom + Nom -->
    <div class="grid gap-5 sm:grid-cols-2">
      <div class="flex flex-col gap-2">
        <label for="register-first-name" class="text-sm font-semibold text-ink"
          >Prénom</label
        >
        <InputText
          id="register-first-name"
          name="first_name"
          placeholder="Jean"
          autocomplete="given-name"
          fluid
          :invalid="$form.first_name?.invalid"
        />
        <Message
          v-if="$form.first_name?.invalid"
          severity="error"
          size="small"
          variant="simple"
        >
          {{ $form.first_name.error.message }}
        </Message>
      </div>

      <div class="flex flex-col gap-2">
        <label for="register-last-name" class="text-sm font-semibold text-ink"
          >Nom</label
        >
        <InputText
          id="register-last-name"
          name="last_name"
          placeholder="Dupont"
          autocomplete="family-name"
          fluid
          :invalid="$form.last_name?.invalid"
        />
        <Message
          v-if="$form.last_name?.invalid"
          severity="error"
          size="small"
          variant="simple"
        >
          {{ $form.last_name.error.message }}
        </Message>
      </div>
    </div>

    <!-- Téléphone -->
    <div class="flex flex-col gap-2">
      <label for="register-phone" class="text-sm font-semibold text-ink">
        Téléphone
        <span class="font-normal text-faint">(WhatsApp de préférence)</span>
      </label>
      <div class="flex gap-2">
        <Select
          name="dial_code"
          :options="DIAL_CODES"
          option-label="label"
          option-value="value"
          class="w-40 shrink-0"
          aria-label="Indicatif pays"
        >
          <template #value="{ value }">{{ value }}</template>
        </Select>
        <InputText
          id="register-phone"
          name="phone"
          type="tel"
          inputmode="tel"
          placeholder="6XX XX XX XX"
          autocomplete="tel-national"
          fluid
          :invalid="$form.phone?.invalid"
        />
      </div>
      <Message
        v-if="$form.phone?.invalid"
        severity="error"
        size="small"
        variant="simple"
      >
        {{ $form.phone.error.message }}
      </Message>
      <p class="text-xs text-faint">Ce numéro vous sert à vous connecter.</p>
    </div>

    <!-- Mot de passe -->
    <div class="flex flex-col gap-2">
      <label for="register-password" class="text-sm font-semibold text-ink"
        >Mot de passe</label
      >
      <Password
        input-id="register-password"
        name="password"
        placeholder="••••••••"
        autocomplete="new-password"
        toggle-mask
        :feedback="false"
        fluid
        :invalid="$form.password?.invalid"
      />
      <Message
        v-if="$form.password?.invalid"
        severity="error"
        size="small"
        variant="simple"
      >
        {{ $form.password.error.message }}
      </Message>
    </div>

    <!-- Comment nous avez-vous connus ? (inutile si l'élève arrive par un lien de parrainage) -->
    <div v-if="!referralCode" class="flex flex-col gap-2">
      <label for="register-acquisition" class="text-sm font-semibold text-ink">
        Comment nous avez-vous connus ?
      </label>
      <Select
        input-id="register-acquisition"
        name="acquisition_source"
        :options="ACQUISITION_OPTIONS"
        option-label="label"
        option-value="value"
        placeholder="Choisissez une réponse"
        fluid
        :invalid="$form.acquisition_source?.invalid"
      />
      <Message
        v-if="$form.acquisition_source?.invalid"
        severity="error"
        size="small"
        variant="simple"
      >
        {{ $form.acquisition_source.error.message }}
      </Message>
    </div>

    <!-- Erreur API -->
    <div
      v-if="auth.error"
      class="flex items-start gap-3 rounded-2xl border border-red-200 bg-red-50 p-3.5 dark:border-red-900 dark:bg-red-950"
    >
      <i
        class="pi pi-exclamation-circle mt-0.5 text-red-600 dark:text-red-400"
      />
      <p class="text-sm font-medium text-red-700 dark:text-red-300">
        {{ auth.error }}
      </p>
    </div>

    <!-- Envoi -->
    <AppButton
      type="submit"
      label="Créer mon compte"
      icon="pi pi-user-plus"
      variant="gradient"
      size="large"
      :loading="auth.loading"
      block
      class="mt-1"
    />

    <!-- Bascule -->
    <p v-if="showSwitch" class="text-center text-sm text-muted">
      Déjà un compte ?
      <button
        type="button"
        class="font-semibold text-primary underline-offset-4 hover:underline"
        @click="handleSwitchToLogin"
      >
        Se connecter
      </button>
    </p>
  </Form>
</template>

<script setup lang="ts">
import { z } from "zod";
import { zodResolver } from "@primevue/forms/resolvers/zod";
import { site } from "~/config/site";
import { DIAL_CODES } from "~/utils/phone";
import { ACQUISITION_OPTIONS } from "~/utils/acquisition";
import type { AcquisitionSource } from "#shared/api/models/AcquisitionSource";

const props = defineProps<{
  referralCode?: string | null;
  showSwitch?: boolean;
}>();

const emit = defineEmits<{
  success: [];
}>();

const auth = useAuthStore();
const { close, switchTab, openLogin } = useAuthModal();

function handleSwitchToLogin() {
  switchTab("login"); // pour le cas où le composant est dans le modal
  openLogin(); // pour le cas où on est sur une page standalone (no-op si déjà ouvert)
}

const toast = useToast();

const initialValues = {
  first_name: "",
  last_name: "",
  dial_code: "+237",
  phone: "",
  password: "",
  acquisition_source: null as AcquisitionSource | null,
};

const resolver = zodResolver(
  z
    .object({
      first_name: z
        .string()
        .min(2, { message: "Prénom requis (min 2 caractères)." }),
      last_name: z
        .string()
        .min(2, { message: "Nom requis (min 2 caractères)." }),
      dial_code: z.string().min(2),
      phone: z
        .string()
        .min(1, { message: "Le numéro de téléphone est obligatoire." })
        .regex(PHONE_INPUT_REGEX, { message: "Numéro de téléphone invalide." }),
      password: z
        .string()
        .min(8, { message: "Mot de passe min 8 caractères." }),
      acquisition_source: z.string().nullable().optional(),
    })
    .superRefine((v, ctx) => {
      // Obligatoire, sauf pour un élève venu par un lien de parrainage
      if (!props.referralCode && !v.acquisition_source) {
        ctx.addIssue({
          code: "custom",
          path: ["acquisition_source"],
          message: "Dites-nous comment vous nous avez connus.",
        });
      }
    }),
);

async function onSubmit({
  valid,
  values,
}: {
  valid: boolean;
  values: {
    first_name?: string;
    last_name?: string;
    dial_code?: string;
    phone?: string;
    password?: string;
    acquisition_source?: AcquisitionSource | null;
  };
}) {
  if (!valid) return;
  if (
    !values.first_name ||
    !values.last_name ||
    !values.phone ||
    !values.password
  )
    return;

  try {
    await auth.register({
      first_name: values.first_name,
      last_name: values.last_name,
      phone: buildPhone(values.dial_code || "+237", values.phone),
      password: values.password,
      referral_code: props.referralCode || undefined,
      acquisition_source: props.referralCode
        ? undefined
        : values.acquisition_source,
    });
    toast.add({
      severity: "success",
      summary: "Compte créé !",
      detail: `Bienvenue sur ${site.name}.`,
      life: 3000,
    });
    close();
    emit("success");
  } catch {
    // erreur déjà dans auth.error
  }
}
</script>

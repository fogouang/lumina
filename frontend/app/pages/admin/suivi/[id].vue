<template>
  <TrackingStudentDetail
    :endpoint="`/v1/activity/students/${route.params.id}`"
    back-link="/admin/suivi"
  />
</template>

<script setup lang="ts">
import { site } from "~/config/site";

definePageMeta({ layout: "admin", middleware: "admin" });

const route = useRoute();

useHead({ title: `Fiche étudiant | Admin ${site.name}` });
</script>
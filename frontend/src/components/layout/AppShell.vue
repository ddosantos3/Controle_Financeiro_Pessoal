<template>
  <div class="flex min-h-screen">
    <SidebarNav />
    <main class="flex-1 px-6 py-8 lg:px-10">
      <Topbar />
      <div class="mt-6">
        <slot />
      </div>
    </main>
  </div>
</template>

<script setup>
import SidebarNav from "./SidebarNav.vue";
import Topbar from "./Topbar.vue";
</script>

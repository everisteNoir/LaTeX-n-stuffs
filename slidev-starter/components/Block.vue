<script setup lang="ts">
// kind: alert | example | plain
defineProps<{ kind?: string; title?: string }>()
</script>

<template>
  <div class="sd-block" :class="'k-' + (kind ?? 'plain')">
    <div v-if="title" class="sd-block-title">{{ title }}</div>
    <slot />
  </div>
</template>

<style scoped>
.sd-block { margin: .7rem 0; padding: .45rem .9rem; border-left: 3px solid #b9b9be; }
.sd-block-title { font-family: var(--sd-font-title); font-weight: 700; font-size: .92rem; color: var(--sd-mute); }
.k-alert { border-left-color: #b4452f; } .k-alert .sd-block-title { color: #b4452f; }
.k-example { border-left-color: #b9b9be; background: rgba(0,0,0,.025); }
</style>

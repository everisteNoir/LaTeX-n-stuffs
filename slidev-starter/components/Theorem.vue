<script setup lang="ts">
// type: theorem | definition | lemma | proposition | example | remark
const props = defineProps<{ type?: string; title?: string }>()
const names: Record<string, string> = { theorem: 'Theorem', definition: 'Definition', lemma: 'Lemma', proposition: 'Proposition', example: 'Example', remark: 'Remark' }
const kind = (props.type ?? 'theorem').toLowerCase()
const cls = kind === 'definition' ? 'sd-def' : (kind === 'example' || kind === 'remark') ? 'sd-soft' : 'sd-main'
</script>

<template>
  <div class="sd-thm" :class="cls">
    <div class="sd-thm-head"><b>{{ names[kind] ?? kind }}</b><span v-if="title"> ({{ title }})</span></div>
    <div class="sd-thm-body"><slot /></div>
  </div>
</template>

<style scoped>
.sd-thm { margin: .8rem 0; padding: .55rem 1rem .6rem 1.1rem; border-left: 4px solid var(--sd-accent); border-radius: 2px; }
.sd-thm-head { font-family: var(--sd-font-title); color: var(--sd-accent); font-size: .95rem; margin-bottom: .15rem; }
.sd-def { border: 1.5px solid var(--sd-accent); border-left-width: 4px; }
.sd-soft { border-left-color: #b9b9be; background: rgba(0,0,0,.025); }
.sd-soft .sd-thm-head { color: var(--sd-mute); }
</style>

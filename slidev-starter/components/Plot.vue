<script setup lang="ts">
import { onMounted, ref, reactive, watch } from 'vue'
import * as FP from 'function-plot'
// <Plot fn="a*sin(b*x)" :params="{a:[0,3,1], b:[1,5,1]}" :domain="[-6.3,6.3]" :range="[-3,3]" caption="..." />
const props = withDefaults(defineProps<{
  fn: string | string[]; params?: Record<string, [number, number, number]>
  domain?: [number, number]; range?: [number, number]; width?: number; height?: number; caption?: string
}>(), { domain: () => [-6, 6], range: () => [-3, 3], width: 560, height: 330 })
const el = ref<HTMLElement>()
const vals = reactive<Record<string, number>>({})
for (const [k, v] of Object.entries(props.params ?? {})) vals[k] = v[2]
const factory: any = [(FP as any).default?.default, (FP as any).default, FP].find((f: any) => typeof f === 'function')
function draw() {
  if (!el.value) return
  const accent = getComputedStyle(el.value).getPropertyValue('--sd-accent').trim() || '#1F3A93'
  const fns = (Array.isArray(props.fn) ? props.fn : [props.fn]).map((f) => ({ fn: f, color: accent, graphType: 'polyline' }))
  factory({ target: el.value, width: props.width, height: props.height, grid: true, disableZoom: true,
    xAxis: { domain: props.domain }, yAxis: { domain: props.range },
    data: fns.map((d) => ({ ...d, scope: { ...vals } })) })
}
onMounted(draw)
watch(vals, draw)
</script>

<template>
  <div class="sd-plot">
    <div ref="el" />
    <div v-if="params" class="sd-sliders">
      <label v-for="(r, k) in params" :key="k">
        <span>{{ k }} = {{ Number(vals[k]).toFixed(2) }}</span>
        <input type="range" :min="r[0]" :max="r[1]" step="0.05" v-model.number="vals[k]" />
      </label>
    </div>
    <div v-if="caption" class="sd-cap">{{ caption }}</div>
  </div>
</template>

<style scoped>
.sd-plot { display: flex; flex-direction: column; align-items: center; }
.sd-sliders { display: flex; gap: 1.6rem; font-size: .8rem; color: var(--sd-mute); margin-top: .3rem; }
.sd-sliders input { accent-color: var(--sd-accent); }
.sd-sliders label { display: flex; flex-direction: column; align-items: center; }
.sd-cap { font-size: .78rem; color: var(--sd-mute); margin-top: .2rem; }
:deep(.function-plot) { font-family: var(--sd-font-text); }
:deep(.function-plot .tick text) { fill: var(--sd-mute); }
</style>

<script setup lang="ts">
import { onMounted, onBeforeUnmount, ref } from 'vue'
import { useSlideContext } from '@slidev/client'
import * as JXGNS from 'jsxgraph'
import '../node_modules/jsxgraph/distrib/jsxgraph.css'
// <Geo :points="[[-3,-1],[3,-1],[0,3]]" :shapes="['polygon','circumcircle','centroid']" caption="Drag the vertices" />
const props = withDefaults(defineProps<{
  points: [number, number][]; shapes?: string[]; bbox?: [number, number, number, number]
  width?: number; height?: number; caption?: string
}>(), { shapes: () => ['polygon'], bbox: () => [-5, 4.5, 5, -3.5], width: 520, height: 340 })
const box = ref<HTMLElement>()
const id = 'geo-' + Math.random().toString(36).slice(2)
const JXG: any = (JXGNS as any).JXG ?? (JXGNS as any).default?.JXG ?? (JXGNS as any).default ?? JXGNS
const { $scale } = useSlideContext()
let board: any
onMounted(() => {
  const accent = getComputedStyle(box.value!).getPropertyValue('--sd-accent').trim() || '#1F3A93'
  board = JXG.JSXGraph.initBoard(id, { boundingbox: props.bbox, axis: false, showCopyright: false, showNavigation: false, keepAspectRatio: true })
  const pts = props.points.map((p, i) => board.create('point', p, { name: String.fromCharCode(65 + i), size: 3, strokeColor: accent, fillColor: accent, label: { fontSize: 14 } }))
  const line = { strokeColor: accent, strokeWidth: 2, fillColor: accent, fillOpacity: 0.06 }
  if (props.shapes.includes('polygon')) board.create('polygon', pts, { ...line, vertices: { visible: true }, borders: { strokeColor: accent, strokeWidth: 2 } })
  if (props.shapes.includes('circumcircle') && pts.length === 3) {
    const c = board.create('circumcenter', pts, { name: 'O', size: 2, strokeColor: '#6b6b6f', fillColor: '#6b6b6f' })
    board.create('circle', [c, pts[0]], { strokeColor: '#6b6b6f', strokeWidth: 1.5, dash: 2, fillOpacity: 0 })
  }
  if (props.shapes.includes('centroid') && pts.length === 3) {
    board.create('point', [() => (pts[0].X() + pts[1].X() + pts[2].X()) / 3, () => (pts[0].Y() + pts[1].Y() + pts[2].Y()) / 3], { name: 'G', size: 2, fixed: true, strokeColor: '#b4452f', fillColor: '#b4452f' })
  }
  if (props.shapes.includes('segments')) for (let i = 0; i < pts.length - 1; i++) board.create('segment', [pts[i], pts[i + 1]], { strokeColor: accent, strokeWidth: 2 })
  const sc = typeof $scale?.value === 'number' ? $scale.value : 1
  board.updateCSSTransforms?.(); if (board.containerObj) board.containerObj.style.touchAction = 'none'
  void sc
})
onBeforeUnmount(() => { try { JXG.JSXGraph.freeBoard(board) } catch {} })
</script>

<template>
  <div class="sd-geo" ref="box">
    <div :id="id" class="jxgbox" :style="{ width: width + 'px', height: height + 'px' }" />
    <div v-if="caption" class="sd-cap">{{ caption }}</div>
  </div>
</template>

<style scoped>
.sd-geo { display: flex; flex-direction: column; align-items: center; }
.jxgbox { border: 1px solid #e3e1da; border-radius: 4px; background: #fff; }
.sd-cap { font-size: .78rem; color: var(--sd-mute); margin-top: .3rem; }
</style>

<script setup lang="ts">
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import type { FireEvent } from '../types'

const props = defineProps<{ events: FireEvent[]; selectedId: number | null }>()
const canvas = ref<HTMLCanvasElement | null>(null)
let frame = 0
let rotation = -0.58

function draw() {
  const element = canvas.value
  if (!element) return
  const rect = element.getBoundingClientRect()
  const ratio = window.devicePixelRatio || 1
  element.width = rect.width * ratio
  element.height = rect.height * ratio
  const context = element.getContext('2d')
  if (!context) return
  context.scale(ratio, ratio)
  const width = rect.width
  const height = rect.height
  const radius = Math.min(width, height) * .39
  const centerX = width * .58
  const centerY = height * .54
  context.clearRect(0, 0, width, height)
  context.beginPath()
  context.arc(centerX, centerY, radius, 0, Math.PI * 2)
  context.fillStyle = '#e4e4e0'
  context.fill()
  context.strokeStyle = '#171717'
  context.lineWidth = 1
  context.stroke()

  context.save()
  context.beginPath()
  context.arc(centerX, centerY, radius, 0, Math.PI * 2)
  context.clip()
  context.strokeStyle = 'rgba(20,20,20,.2)'
  context.lineWidth = .7
  for (let latitude = -60; latitude <= 60; latitude += 30) {
    const y = centerY - Math.sin(latitude * Math.PI / 180) * radius
    const half = Math.cos(latitude * Math.PI / 180) * radius
    context.beginPath(); context.ellipse(centerX, y, half, radius * .12, 0, 0, Math.PI * 2); context.stroke()
  }
  for (let longitude = -150; longitude <= 180; longitude += 30) {
    const x = centerX + Math.sin((longitude * Math.PI / 180) + rotation) * radius
    const half = Math.abs(Math.cos((longitude * Math.PI / 180) + rotation)) * radius
    context.beginPath(); context.ellipse(x, centerY, Math.max(2, half * .16), radius, 0, 0, Math.PI * 2); context.stroke()
  }
  // Abstract land masses preserve the reference's cartographic reading without shipping third-party map artwork.
  context.fillStyle = 'rgba(108,108,104,.42)'
  const land = [[-.44,-.1,.25,.18],[.02,-.25,.32,.15],[.25,.1,.26,.17],[-.1,.28,.2,.12]]
  land.forEach(([x, y, w, h]) => { context.beginPath(); context.ellipse(centerX + x * radius, centerY + y * radius, w * radius, h * radius, -.22, 0, Math.PI * 2); context.fill() })
  props.events.forEach((event) => {
    const longitude = event.longitude * Math.PI / 180 + rotation
    const latitude = event.latitude * Math.PI / 180
    const visible = Math.cos(longitude) > -.08
    if (!visible) return
    const x = centerX + Math.sin(longitude) * Math.cos(latitude) * radius
    const y = centerY - Math.sin(latitude) * radius
    const selected = event.id === props.selectedId
    context.beginPath(); context.arc(x, y, selected ? 5 : 3.5, 0, Math.PI * 2); context.fillStyle = '#f02d28'; context.fill()
    if (selected) { context.beginPath(); context.arc(x, y, 11, 0, Math.PI * 2); context.strokeStyle = 'rgba(240,45,40,.55)'; context.stroke() }
  })
  context.restore()
  rotation += .0018
  frame = requestAnimationFrame(draw)
}

onMounted(draw)
watch(() => [props.events, props.selectedId], draw, { deep: true })
onBeforeUnmount(() => cancelAnimationFrame(frame))
</script>

<template><div class="globe-stage"><div class="globe-meta"><span>LIVE FIRE LOCATIONS</span><b>{{ events.length.toString().padStart(2, '0') }} EVENTS</b></div><canvas ref="canvas" aria-label="林火事件动态地球分布图"></canvas><div class="globe-coordinates"><span>LAT / {{ selectedId ? events.find((event) => event.id === selectedId)?.latitude.toFixed(4) : '47.1673' }}</span><span>LON / {{ selectedId ? events.find((event) => event.id === selectedId)?.longitude.toFixed(4) : '119.9432' }}</span></div></div></template>

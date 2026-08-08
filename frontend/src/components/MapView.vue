<script setup lang="ts">
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import L from 'leaflet'
import type { FireEvent } from '../types'
import GlobeView from './GlobeView.vue'

const props = defineProps<{ events: FireEvent[]; selectedId: number | null }>()
const emit = defineEmits<{ select: [event: FireEvent] }>()

let map: L.Map | null = null
let markers = L.layerGroup()
let amap: AMap.Map | null = null
let amapMarkers: AMap.Marker[] = []
let satelliteLayer: AMap.TileLayer | null = null
const satelliteEnabled = ref(false)
const mapReady = ref(false)

declare global {
  interface Window { AMap?: typeof AMap }
}

function loadAmap(key: string) {
  if (window.AMap) return Promise.resolve(window.AMap)
  return new Promise<typeof AMap>((resolve, reject) => {
    const script = document.createElement('script')
    script.src = `https://webapi.amap.com/maps?v=2.0&key=${encodeURIComponent(key)}`
    script.async = true
    script.onload = () => window.AMap ? resolve(window.AMap) : reject(new Error('AMap failed to initialize'))
    script.onerror = () => reject(new Error('AMap script failed to load'))
    document.head.appendChild(script)
  })
}

function colorFor(risk: FireEvent['risk_level']) {
  return risk === '高' ? '#c83d2d' : risk === '中' ? '#d78f18' : '#2a7358'
}

function refreshMarkers() {
  if (amap) {
    amap.remove(amapMarkers)
    amapMarkers = props.events.map((event) => {
      const marker = new window.AMap!.Marker({
        position: [event.longitude, event.latitude],
        title: `${event.location_name} - ${event.risk_level}`,
        anchor: 'bottom-center',
        content: `<span style="display:block;width:${event.id === props.selectedId ? 22 : 16}px;height:${event.id === props.selectedId ? 22 : 16}px;border:2px solid #fff;border-radius:50%;background:${colorFor(event.risk_level)};box-shadow:0 1px 3px rgba(0,0,0,.28);animation:${event.risk_level === '高' ? 'risk-pulse 1.8s ease-in-out infinite' : 'none'}"></span>`,
      })
      marker.on('click', () => emit('select', event))
      return marker
    })
    amap.add(amapMarkers)
    return
  }
  if (!map) return
  markers.clearLayers()
  props.events.forEach((event) => {
    const marker = L.circleMarker([event.latitude, event.longitude], {
      radius: event.id === props.selectedId ? 11 : 8,
      color: '#ffffff',
      weight: 2,
      fillColor: colorFor(event.risk_level),
      fillOpacity: 1,
    })
    marker.bindTooltip(`${event.location_name} · ${event.risk_level}风险`, { direction: 'top' })
    marker.on('click', () => emit('select', event))
    markers.addLayer(marker)
  })
}

watch(() => [props.events, props.selectedId], refreshMarkers, { deep: true })

onMounted(() => {
  const amapKey = import.meta.env.VITE_AMAP_KEY?.trim()
  if (amapKey) {
    loadAmap(amapKey)
      .then((AMap) => {
        amap = new AMap.Map('event-map', {
          center: [119.9432, 47.1673],
          zoom: 6,
          viewMode: '2D',
        })
        mapReady.value = true
        refreshMarkers()
      })
      .catch(() => initializeLeaflet())
    return
  }
  initializeLeaflet()
})

function initializeLeaflet() {
  map = L.map('event-map', { zoomControl: false }).setView([47.1673, 119.9432], 7)
  L.control.zoom({ position: 'bottomright' }).addTo(map)
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 19,
    attribution: '&copy; OpenStreetMap contributors',
  }).addTo(map)
  markers.addTo(map)
  refreshMarkers()
}

function toggleSatellite() {
  if (!amap || !window.AMap) return
  if (!satelliteLayer) satelliteLayer = new window.AMap.TileLayer.Satellite()
  satelliteEnabled.value = !satelliteEnabled.value
  if (satelliteEnabled.value) amap.add(satelliteLayer)
  else amap.remove(satelliteLayer)
}

watch(
  () => props.selectedId,
  (id) => {
    const event = props.events.find((item) => item.id === id)
    if (event && amap) amap.setZoomAndCenter(10, [event.longitude, event.latitude])
    if (event && map) map.flyTo([event.latitude, event.longitude], 10, { duration: 0.65 })
  },
)

onBeforeUnmount(() => {
  map?.remove()
  amap?.destroy()
})
</script>

<template>
  <section class="map-surface" aria-label="林火事件地图">
    <div class="surface-heading">
      <div>
        <p class="section-label">空间态势</p>
        <h2>事件分布图</h2>
      </div>
      <div class="legend" aria-label="风险图例">
        <span><i class="dot danger"></i>高风险</span>
        <span><i class="dot warning"></i>中风险</span>
        <span><i class="dot normal"></i>低风险</span>
      </div>
      <button v-if="mapReady" class="map-mode-button" type="button" @click="toggleSatellite">{{ satelliteEnabled ? '标准图' : '卫星图' }}</button>
    </div>
    <GlobeView :events="events" :selected-id="selectedId" />
    <div id="event-map" class="map-canvas"></div>
  </section>
</template>

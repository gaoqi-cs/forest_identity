<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { Download, Flame, ArrowUpRight, RefreshCw, Search, ShieldCheck, Thermometer, Wind } from 'lucide-vue-next'
import EventDetail from './components/EventDetail.vue'
import MapView from './components/MapView.vue'
import UploadAnalysis from './components/UploadAnalysis.vue'
import type { FireEvent, Stats } from './types'

const events = ref<FireEvent[]>([])
const API_BASE = 'http://127.0.0.1:8000/api/v1'
const stats = ref<Stats | null>(null)
const selectedId = ref<number | null>(null)
const busy = ref(false)
const loadError = ref('')
const query = ref('')
const riskFilter = ref('全部')
const statusFilter = ref('全部')
const weather = ref<{ temperature?: number; humidity?: number; windspeed?: number; winddirection?: number } | null>(null)
const weatherLoading = ref(false)
const menuOpen = ref(false)
const activeModule = ref('overview')
const selectedEvent = computed(() => events.value.find((item) => item.id === selectedId.value) ?? null)
const visibleEvents = computed(() => events.value.filter((event) => {
  const matchesQuery = !query.value || `${event.location_name} ${event.id}`.toLowerCase().includes(query.value.toLowerCase())
  const matchesRisk = riskFilter.value === '全部' || event.risk_level === riskFilter.value
  const matchesStatus = statusFilter.value === '全部' || event.status === statusFilter.value
  return matchesQuery && matchesRisk && matchesStatus
}))
const signalBars = computed(() => visibleEvents.value.slice(0, 12).reverse().map((event) => Math.max(18, Math.round(event.confidence * 100))))

async function loadData() {
  busy.value = true
  loadError.value = ''
  try {
    const [eventsResponse, statsResponse] = await Promise.all([fetch(`${API_BASE}/events`), fetch(`${API_BASE}/stats`)])
    if (!eventsResponse.ok || !statsResponse.ok) throw new Error('服务暂不可用')
    const list = await eventsResponse.json()
    events.value = list.items
    stats.value = await statsResponse.json()
    if (!selectedId.value && events.value[0]) selectedId.value = events.value[0].id
  } catch (reason) {
    loadError.value = reason instanceof Error ? reason.message : '服务暂不可用'
  } finally { busy.value = false }
}

function onAnalysis(event: FireEvent) {
  events.value.unshift(event)
  selectedId.value = event.id
  loadData()
}

function setModule(module: string) { activeModule.value = module; menuOpen.value = false }

async function loadWeather(event: FireEvent | null) {
  if (!event) { weather.value = null; return }
  weatherLoading.value = true
  try {
    const response = await fetch(`https://api.open-meteo.com/v1/forecast?latitude=${event.latitude}&longitude=${event.longitude}&current=temperature_2m,relative_humidity_2m,wind_speed_10m,wind_direction_10m&timezone=Asia%2FShanghai`)
    if (!response.ok) throw new Error('weather unavailable')
    const current = (await response.json()).current
    weather.value = { temperature: current.temperature_2m, humidity: current.relative_humidity_2m, windspeed: current.wind_speed_10m, winddirection: current.wind_direction_10m }
  } catch { weather.value = null }
  finally { weatherLoading.value = false }
}

watch(selectedEvent, loadWeather)

async function updateStatus(status: FireEvent['status']) {
  if (!selectedEvent.value) return
  const response = await fetch(`${API_BASE}/events/${selectedEvent.value.id}/status`, {
    method: 'PATCH', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ status }),
  })
  if (response.ok) {
    const updated = await response.json() as FireEvent
    events.value = events.value.map((item) => item.id === updated.id ? updated : item)
    loadData()
  }
}

onMounted(loadData)
</script>

<template>
  <!-- THESIS: A working forest-monitoring console where image evidence and geographic events share one operational view, refusing the generic dashboard-card grid.
  OWN-WORLD: Topographic survey-sheet clarity in forest green, signal orange, risk red, mineral gray and precise high-contrast controls.
  STORY: A reviewer uploads an image, sees the actual detection evidence, locates the event, and records a human decision.
  FIRST VIEWPORT: A compact command bar leads to an image-analysis tool, a full-height map, and an evidence pane; the upload action is immediately visible.
  FORM: Candidate 6, topographic survey sheet staging, seed bcd2c0c9.
  FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, and DESIGN.md. -->
  <main class="app-shell">
    <header class="command-bar">
      <div class="brand-lockup"><span class="brand-mark"><Flame :size="20" /></span><div><h1>林火识别 / FIELD INTELLIGENCE</h1><p>INNER MONGOLIA · FOREST MONITORING NODE</p></div></div>
      <nav class="global-nav" aria-label="主导航"><button class="nav-menu-trigger" type="button" @click="menuOpen = !menuOpen">模块 <span>⌄</span></button><div v-if="menuOpen" class="nav-dropdown"><button type="button" @click="setModule('analysis')">01 / 图像研判 <small>上传与识别</small></button><button type="button" @click="setModule('map')">02 / 空间态势 <small>地球与地图</small></button><button type="button" @click="setModule('events')">03 / 事件台账 <small>筛选与复核</small></button><button type="button" @click="setModule('evaluation')">04 / 实验记录 <small>气象与模型</small></button></div></nav>
      <div class="system-status"><ShieldCheck :size="17" /><span>{{ stats?.detector_mode ?? '正在连接识别服务' }}</span><i></i></div>
      <div class="header-actions">
        <button class="icon-button" type="button" title="刷新事件" :disabled="busy" @click="loadData"><RefreshCw :class="{ spin: busy }" :size="18" /></button>
        <button class="top-cta" type="button" @click="setModule('analysis')">开始研判 <ArrowUpRight :size="15" /></button>
      </div>
    </header>

    <section v-if="stats" class="status-strip" aria-label="系统统计">
      <span><b>{{ stats.total }}</b>已建事件</span><span><b>{{ stats.pending }}</b>待复核</span><span><b>{{ stats.high_risk }}</b>高风险</span><span><b>{{ stats.confirmed }}</b>已确认</span><span class="latest">最后更新 {{ stats.latest_at ? new Date(stats.latest_at).toLocaleString('zh-CN') : '暂无事件' }}</span>
    </section>
    <p v-if="loadError" class="load-error" role="alert">{{ loadError }}。请启动后端服务后刷新页面。</p>

    <section v-if="activeModule === 'overview'" class="overview-hero">
      <div class="hero-copy"><p class="hero-kicker">FOREST FIRE INTELLIGENCE / 2026</p><h2>监测森林。<br /><em>提前行动。</em></h2><p>把图像证据、空间态势和人工复核，收束成一条清晰的林火研判链路。</p><button class="hero-link" type="button" @click="setModule('analysis')">打开图像研判 <ArrowUpRight :size="16" /></button></div>
      <div class="hero-orbit"><div class="orbit-line orbit-one"></div><div class="orbit-line orbit-two"></div><div class="hero-core"><Flame :size="32" /><span>LIVE</span></div><i v-for="(bar, index) in signalBars" :key="index" class="hero-signal" :style="{ transform: `rotate(${index * 30}deg) translateY(-${110 + bar / 6}px)` }"></i></div>
      <div class="hero-index"><span>当前节点</span><b>阿尔山国家森林公园</b><span>47.1673° N / 119.9432° E</span><span>{{ visibleEvents.length.toString().padStart(2, '0') }} 条可追溯事件</span></div>
    </section>

    <section v-if="activeModule === 'analysis'" class="module-page"><div class="module-heading"><p>01 / IMAGE ANALYSIS</p><h2>图像研判</h2></div><div class="workbench analysis-workbench"><UploadAnalysis @complete="onAnalysis" /><EventDetail :event="selectedEvent" @status="updateStatus" /></div></section>
    <section v-if="activeModule === 'map'" class="module-page"><div class="module-heading"><p>02 / SPATIAL INTELLIGENCE</p><h2>空间态势</h2></div><MapView :events="visibleEvents" :selected-id="selectedId" @select="selectedId = $event.id" /></section>

    <section v-if="activeModule === 'evaluation'" class="insight-strip module-page" aria-label="辅助研判">
      <div class="insight-panel">
        <div class="surface-heading"><div><p class="section-label">环境辅助</p><h2>当前点位气象</h2></div><span>{{ weatherLoading ? '正在获取' : 'Open-Meteo · 无需密钥' }}</span></div>
        <div v-if="weather" class="weather-grid"><span><Thermometer :size="16" />{{ weather.temperature }}°C</span><span><Wind :size="16" />{{ weather.windspeed }} km/h</span><span>湿度 {{ weather.humidity }}%</span><span>风向 {{ weather.winddirection }}°</span></div>
        <p v-else class="muted-note">暂无气象数据。请检查网络连接；气象信息仅用于辅助研判。</p>
      </div>
      <div class="insight-panel evaluation-panel"><div class="surface-heading"><div><p class="section-label">实验记录</p><h2>模型评估状态</h2></div><span>{{ stats?.detector_mode ?? '未连接' }}</span></div><div class="metric-grid"><span><b>未评估</b><small>Precision</small></span><span><b>未评估</b><small>Recall</small></span><span><b>未评估</b><small>F1</small></span><span><b>未评估</b><small>mAP</small></span></div><div class="signal-chart" aria-label="事件置信度轨迹"><i v-for="(bar, index) in signalBars" :key="index" :style="{ height: `${bar}%` }"></i></div><p class="muted-note">配置真实标注数据集和 YOLO 权重后，在此记录可复现评估结果。</p></div>
    </section>

    <section v-if="activeModule === 'events'" class="event-ledger module-page" aria-labelledby="ledger-title">
      <div class="surface-heading"><div><p class="section-label">03 / EVENT LEDGER</p><h2 id="ledger-title">识别与复核记录</h2></div><span>{{ visibleEvents.length }} / {{ events.length }} 条记录</span></div>
      <a class="export-button ledger-export" :href="`${API_BASE}/events.csv`"><Download :size="15" />导出 CSV</a>
      <div class="ledger-filters"><label><Search :size="15" aria-hidden="true" /><input v-model="query" placeholder="搜索地点或事件编号" /></label><select v-model="riskFilter"><option>全部</option><option>高</option><option>中</option><option>低</option></select><select v-model="statusFilter"><option>全部</option><option>待复核</option><option>已确认</option><option>已排除</option></select></div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>时间</th><th>地点</th><th>风险</th><th>置信度</th><th>识别依据</th><th>复核状态</th><th>定位</th></tr></thead>
          <tbody>
            <tr v-for="event in visibleEvents" :key="event.id" :class="{ selected: selectedId === event.id }" tabindex="0" @click="selectedId = event.id" @keydown.enter="selectedId = event.id">
              <td>{{ new Date(event.created_at).toLocaleString('zh-CN') }}</td><td>{{ event.location_name }}</td><td><span class="risk-badge" :class="`risk-${event.risk_level}`">{{ event.risk_level }}</span></td><td>{{ Math.round(event.confidence * 100) }}%</td><td>火焰 {{ event.fire_regions }} / 烟雾 {{ event.smoke_regions }}</td><td>{{ event.status }}</td><td>{{ event.latitude.toFixed(4) }}, {{ event.longitude.toFixed(4) }}</td>
            </tr>
            <tr v-if="!events.length"><td colspan="7" class="empty-row">尚无事件。上传图像后将在这里形成可追溯记录。</td></tr>
          </tbody>
        </table>
      </div>
    </section>
  </main>
</template>

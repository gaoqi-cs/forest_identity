<script setup lang="ts">
import { computed } from 'vue'
import { CheckCircle2, CircleX, Flame, ScanSearch, Wind } from 'lucide-vue-next'
import type { FireEvent } from '../types'

const props = defineProps<{ event: FireEvent | null }>()
const emit = defineEmits<{ status: [status: FireEvent['status']] }>()
const apiOrigin = window.location.port === '5173' ? 'http://127.0.0.1:8000' : ''
const imageUrl = computed(() => props.event ? `${apiOrigin}${props.event.annotated_url}` : '')
</script>

<template>
  <section class="detail-panel" aria-label="识别结果详情">
    <template v-if="event">
      <div class="detail-title">
        <div>
          <p class="section-label">识别结果 #{{ event.id }}</p>
          <h2>{{ event.location_name }}</h2>
        </div>
        <span class="risk-badge" :class="`risk-${event.risk_level}`">{{ event.risk_level }}风险</span>
      </div>
      <img class="analysis-image result-reveal" :src="imageUrl" alt="带检测框的林火识别结果" />
      <dl class="evidence-grid">
        <div><dt><Flame :size="15" />火焰候选</dt><dd>{{ event.fire_regions }} 个区域</dd></div>
        <div><dt><Wind :size="15" />烟雾候选</dt><dd>{{ event.smoke_regions }} 个区域</dd></div>
        <div><dt><ScanSearch :size="15" />最高置信度</dt><dd>{{ Math.round(event.confidence * 100) }}%</dd></div>
        <div><dt>识别方法</dt><dd>{{ event.detector }}</dd></div>
      </dl>
      <div class="status-actions">
        <button type="button" class="confirm" @click="emit('status', '已确认')"><CheckCircle2 :size="17" />确认事件</button>
        <button type="button" class="exclude" @click="emit('status', '已排除')"><CircleX :size="17" />排除误报</button>
      </div>
    </template>
    <div v-else class="empty-detail">
      <ScanSearch :size="28" aria-hidden="true" />
      <p>上传图像或选择地图事件以查看识别依据。</p>
    </div>
  </section>
</template>

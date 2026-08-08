<script setup lang="ts">
import { ref } from 'vue'
import { ImageUp, LoaderCircle, MapPin } from 'lucide-vue-next'
import type { FireEvent } from '../types'

const emit = defineEmits<{ complete: [event: FireEvent] }>()
const API_BASE = 'http://127.0.0.1:8000/api/v1'
const fileInput = ref<HTMLInputElement | null>(null)
const selectedFile = ref<File | null>(null)
const locationName = ref('内蒙古自治区兴安盟阿尔山国家森林公园林区')
const latitude = ref('47.1673')
const longitude = ref('119.9432')
const loading = ref(false)
const error = ref('')

function selectFile() { fileInput.value?.click() }
function onFile(event: Event) {
  selectedFile.value = (event.target as HTMLInputElement).files?.[0] ?? null
  error.value = ''
}

async function analyze() {
  if (!selectedFile.value) { error.value = '请选择一张 JPG、PNG 或 WebP 图片。'; return }
  loading.value = true
  error.value = ''
  const form = new FormData()
  form.append('image', selectedFile.value)
  form.append('location_name', locationName.value)
  form.append('latitude', latitude.value)
  form.append('longitude', longitude.value)
  try {
    const response = await fetch(`${API_BASE}/analysis`, { method: 'POST', body: form })
    const payload = await response.json()
    if (!response.ok) throw new Error(payload.detail ?? '识别任务提交失败')
    emit('complete', payload as FireEvent)
  } catch (reason) {
    error.value = reason instanceof Error ? reason.message : '网络异常，请检查后端服务。'
  } finally { loading.value = false }
}
</script>

<template>
  <section class="analysis-tool" :class="{ 'is-analyzing': loading }" aria-labelledby="analysis-title">
    <div class="tool-heading">
      <div>
        <p class="section-label">新建研判</p>
        <h2 id="analysis-title">上传监测图像</h2>
      </div>
      <span class="baseline-tag">像素规则基线</span>
    </div>
    <button class="drop-zone" type="button" @click="selectFile">
      <ImageUp :size="28" aria-hidden="true" />
      <span>{{ selectedFile?.name ?? '选择图像文件' }}</span>
      <small>JPG、PNG、WebP，最大 12 MB</small>
    </button>
    <input ref="fileInput" class="sr-only" type="file" accept="image/jpeg,image/png,image/webp" @change="onFile" />
    <div class="field-grid">
      <label>地点名称<input v-model="locationName" maxlength="120" /></label>
      <label><span><MapPin :size="14" aria-hidden="true" />纬度</span><input v-model="latitude" inputmode="decimal" /></label>
      <label><span><MapPin :size="14" aria-hidden="true" />经度</span><input v-model="longitude" inputmode="decimal" /></label>
    </div>
    <p v-if="error" class="form-error" role="alert">{{ error }}</p>
    <button class="primary-action" type="button" :disabled="loading" @click="analyze">
      <LoaderCircle v-if="loading" class="spin" :size="18" aria-hidden="true" />
      <ImageUp v-else :size="18" aria-hidden="true" />
      {{ loading ? '正在计算图像区域' : '开始识别并定位' }}
    </button>
    <p class="tool-note">结果仅供辅助研判；请结合现场、气象与监管信息复核。</p>
  </section>
</template>

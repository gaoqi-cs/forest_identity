<script setup lang="ts">
import { ref } from 'vue'
import { ArrowRight, Eye, EyeOff, Flame, LockKeyhole, ScanLine, ShieldCheck, UserRound } from 'lucide-vue-next'

const emit = defineEmits<{ login: [] }>()
const username = ref('admin')
const password = ref('')
const showPassword = ref(false)
const error = ref('')
const loading = ref(false)

function submit() {
  if (!username.value.trim() || !password.value) {
    error.value = '请输入账号和密码'
    return
  }
  loading.value = true
  error.value = ''
  window.setTimeout(() => {
    if (username.value.trim() === 'admin' && password.value === 'forest2026') {
      localStorage.setItem('forest-fire-auth-v2', '1')
      emit('login')
    } else {
      error.value = '演示账号或密码不正确'
    }
    loading.value = false
  }, 420)
}
</script>

<template>
  <main class="login-shell">
    <div class="login-ambient" aria-hidden="true"><span class="scan-beam"></span><span class="contour contour-a"></span><span class="contour contour-b"></span></div>
    <header class="login-topbar"><div class="login-brand"><span class="login-mark"><Flame :size="19" /></span><span>林火识别与态势研判</span></div><span class="login-status"><i></i>监测节点 · 内蒙古林区</span></header>
    <section class="login-layout">
      <div class="login-intro">
        <p class="login-kicker">FOREST FIRE INTELLIGENCE / 01</p>
        <h1>把火情证据<br /><em>变成行动。</em></h1>
        <p class="login-description">图像识别、地理定位与人工复核汇聚在同一条工作链路，为林区监测提供可追溯的辅助研判。</p>
        <div class="login-signals"><span><ScanLine :size="16" />图像证据</span><span><ShieldCheck :size="16" />人工复核</span></div>
      </div>
      <form class="login-panel" @submit.prevent="submit">
        <div class="login-panel-head"><div><p class="section-label">安全入口</p><h2>进入监测台</h2></div><span class="login-index">01 / 03</span></div>
        <label class="login-field"><span>账号</span><div><UserRound :size="17" aria-hidden="true" /><input v-model="username" autocomplete="username" placeholder="输入监测账号" /></div></label>
        <label class="login-field"><span>密码</span><div><LockKeyhole :size="17" aria-hidden="true" /><input v-model="password" :type="showPassword ? 'text' : 'password'" autocomplete="current-password" placeholder="输入访问密码" /><button class="password-toggle" type="button" :aria-label="showPassword ? '隐藏密码' : '显示密码'" @click="showPassword = !showPassword"><EyeOff v-if="showPassword" :size="17" /><Eye v-else :size="17" /></button></div></label>
        <p v-if="error" class="login-error" role="alert">{{ error }}</p>
        <button class="login-submit" type="submit" :disabled="loading"><span>{{ loading ? '正在验证入口' : '进入监测台' }}</span><ArrowRight :size="18" aria-hidden="true" /></button>
        <p class="login-footnote">演示环境 · 仅用于本科毕业设计系统验证</p>
      </form>
    </section>
    <footer class="login-footer"><span>47.1673° N / 119.9432° E</span><span>BASELINE DETECTOR · HUMAN REVIEW</span></footer>
  </main>
</template>

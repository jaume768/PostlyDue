<template>
  <div style="font-family: sans-serif; padding: 2rem; text-align: center;">
    <h1>PostlyDue</h1>
    <p>Base de desarrollo lista. Frontend Vue 3 + Vite funcionando.</p>
    <p v-if="health">Backend status: <strong>{{ health.status }}</strong></p>
    <p v-else>Conectando con el backend...</p>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getHealth } from '../services/api'

const health = ref(null)

onMounted(async () => {
  try {
    health.value = await getHealth()
  } catch (e) {
    console.error('No se pudo conectar con el backend:', e)
  }
})
</script>

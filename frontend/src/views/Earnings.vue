<script setup>
import { onMounted, ref } from 'vue';
import { useTaskStore } from '../stores/tasks.js';

const store = useTaskStore();
const myEarnings = ref(0);

onMounted(async () => {
    // В реальном приложении это будет загрузка данных о заработке с бэкенда
    // await store.fetchEarnings(store.currentUserId);
    // myEarnings.value = store.myEarnings;
    myEarnings.value = 12000; // Имитация данных
});
</script>

<template>
  <div class="text-center py-12 px-6 bg-gray-100 rounded-2xl shadow-inner">
    <h2 class="text-3xl font-bold text-gray-900 mb-2">Ваш заработок</h2>
    <p class="text-5xl font-extrabold text-gray-800">{{ myEarnings }} ₽</p>
  </div>
</template>

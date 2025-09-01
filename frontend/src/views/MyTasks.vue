<script setup>
import { onMounted } from 'vue';
import { useTaskStore } from '../stores/tasks.js';
import TaskCard from '../components/TaskCard.vue';

const store = useTaskStore();

const markTaskCompleted = async (taskId) => {
  await store.updateTaskStatus(taskId, 'completed');
};

const viewTaskDetails = (task) => {
  // Logic to show a modal or navigate to task details page
  console.log('Viewing details for:', task.title);
};

onMounted(() => {
  // Здесь должен быть реальный userId, например из аутентификации
  const userId = 1;
  store.fetchTasks(userId);
});
</script>

<template>
  <div>
    <h2 class="text-2xl font-bold mb-4">Мои задачи</h2>
    <div v-if="store.isLoading" class="text-center text-gray-500">Загрузка...</div>
    <div v-else-if="store.error" class="text-center text-red-500">Ошибка: {{ store.error }}</div>
    <div v-else-if="store.tasks.length > 0" class="space-y-4">
      <TaskCard
        v-for="task in store.tasks"
        :key="task.id"
        :task="task"
        @mark-completed="markTaskCompleted"
        @view-details="viewTaskDetails(task)"
      />
    </div>
    <div v-else class="text-center text-gray-500 mt-8">
      У вас пока нет задач.
    </div>
  </div>
</template>

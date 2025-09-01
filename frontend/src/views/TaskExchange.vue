<script setup>
import { onMounted } from 'vue';
import { useTaskStore } from '../stores/tasks.js';
import TaskCard from '../components/TaskCard.vue';

const store = useTaskStore();

const takeTaskInWork = async (taskId) => {
  // Здесь должен быть реальный userId
  const userId = 1;
  await store.updateTaskAssignee(taskId, userId);
  store.fetchTaskExchange(); // Обновить список
};

const viewTaskDetails = (task) => {
  console.log('Viewing details for:', task.title);
};

onMounted(() => {
  store.fetchTaskExchange();
});
</script>

<template>
  <div>
    <h2 class="text-2xl font-bold mb-4">Биржа задач</h2>
    <div v-if="store.isLoading" class="text-center text-gray-500">Загрузка...</div>
    <div v-else-if="store.error" class="text-center text-red-500">Ошибка: {{ store.error }}</div>
    <div v-else-if="store.tasks.length > 0" class="space-y-4">
      <TaskCard
        v-for="task in store.tasks"
        :key="task.id"
        :task="task"
        :is-exchange="true"
        @take-in-work="takeTaskInWork"
        @view-details="viewTaskDetails(task)"
      />
    </div>
    <div v-else class="text-center text-gray-500 mt-8">
      На бирже пока нет доступных задач.
    </div>
  </div>
</template>

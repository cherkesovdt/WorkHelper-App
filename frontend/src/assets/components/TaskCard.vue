<script setup>
import { computed } from 'vue';

const props = defineProps({
  task: {
    type: Object,
    required: true,
  },
  isExchange: {
    type: Boolean,
    default: false,
  },
});

const isUrgent = computed(() => props.task.is_urgent);
const isOnReview = computed(() => props.task.status === 'on_review');

const taskClass = computed(() => {
  return {
    'high-priority': isUrgent.value,
    'on-review': isOnReview.value,
    'completed-task': props.task.status === 'completed'
  };
});

const emit = defineEmits(['take-in-work', 'mark-completed', 'view-details']);
</script>

<template>
  <div class="task-card flex flex-col space-y-3" :class="taskClass">
    <h3 @click="emit('view-details')" class="text-lg font-bold cursor-pointer">
      {{ task.title }}
    </h3>
    <div class="flex items-center space-x-2 text-sm text-gray-600">
      <span v-if="isUrgent" class="text-red-500">🔥 Срочная</span>
      <span v-if="isOnReview" class="text-yellow-500">⚠️ На доработке</span>
      <span>Сложность: {{ task.complexity }}</span>
    </div>
    <div class="flex items-center justify-between mt-auto pt-3 border-t border-gray-200">
      <div v-if="task.deadline" class="text-sm text-gray-500">
        Дедлайн: {{ task.deadline }}
      </div>
      <button v-if="isExchange" @click="emit('take-in-work', task.id)" class="bg-gray-900 text-white font-medium py-1 px-3 rounded-lg button">
        Взять в работу
      </button>
      <button v-else @click="emit('mark-completed', task.id)" class="bg-gray-900 text-white font-medium py-1 px-3 rounded-lg button">
        Выполнена
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue';
import { useTaskStore } from './stores/tasks.js';
import MyTasks from './views/MyTasks.vue';
import TaskExchange from './views/TaskExchange.vue';
import Earnings from './views/Earnings.vue';
import CreateTask from './views/CreateTask.vue';
import ProcessTasks from './views/ProcessTasks.vue';

const activeSection = ref('myTasks');
const store = useTaskStore();

const user = ref({
  name: 'Имя Пользователя',
  telegramId: '123456789', // Placeholder
  isTeamLead: false,
  avatar: 'https://placehold.co/40x40/cbd5e1/4b5563?text=user'
});

const navButtonClasses = (section) => {
  return [
    'nav-btn font-medium py-2 px-4 rounded-xl shadow-md transition-all button',
    activeSection.value === section ? 'bg-gray-900 text-white' : 'bg-gray-200 text-gray-700'
  ];
};

const toggleRole = async () => {
  user.value.isTeamLead = !user.value.isTeamLead;
  // TODO: Здесь будет логика смены роли через API
  // await store.updateUserRole(user.value.telegramId, user.value.isTeamLead);
};

onMounted(async () => {
  // Имитация загрузки данных пользователя с бэкенда
  // const userData = await store.fetchUser(store.currentUserId);
  // if (userData) {
  //   user.value = userData;
  // }
});
</script>

<template>
  <div class="p-4 bg-gray-100 min-h-screen font-sans">
    <div id="app" class="max-w-xl mx-auto bg-white rounded-2xl shadow-xl p-6">
      <!-- Header -->
      <header class="flex items-center justify-between mb-6 pb-4 border-b border-gray-200">
        <div class="flex items-center space-x-3">
          <img :src="user.avatar" alt="User avatar" class="w-10 h-10 rounded-full border-2 border-gray-900">
          <span class="text-xl font-semibold">{{ user.name }}</span>
        </div>
        <div class="flex items-center space-x-2">
          <span class="text-gray-500">Роль:</span>
          <button @click="toggleRole" class="bg-gray-900 text-white text-sm font-medium py-1 px-3 rounded-full shadow-md transition-colors button">
            {{ user.isTeamLead ? 'Тимлид' : 'Юзер' }}
          </button>
        </div>
      </header>

      <!-- Navigation -->
      <nav class="grid grid-cols-2 md:grid-cols-3 gap-3 mb-6">
        <button @click="activeSection = 'myTasks'" :class="navButtonClasses('myTasks')">Мои задачи</button>
        <button @click="activeSection = 'earnings'" :class="navButtonClasses('earnings')">Заработок</button>
        <button @click="activeSection = 'taskExchange'" :class="navButtonClasses('taskExchange')">Биржа задач</button>
        <button v-if="user.isTeamLead" @click="activeSection = 'createTask'" :class="navButtonClasses('createTask')">Создать задачу</button>
        <button v-if="user.isTeamLead" @click="activeSection = 'processTasks'" :class="navButtonClasses('processTasks')">Обработать задачи</button>
      </nav>

      <!-- Main Content Area -->
      <main>
        <MyTasks v-if="activeSection === 'myTasks'" />
        <Earnings v-if="activeSection === 'earnings'" />
        <TaskExchange v-if="activeSection === 'taskExchange'" />
        <CreateTask v-if="activeSection === 'createTask'" />
        <ProcessTasks v-if="activeSection === 'processTasks'" />
      </main>
    </div>
  </div>
</template>

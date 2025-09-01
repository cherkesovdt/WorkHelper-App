import { defineStore } from 'pinia';
import { ref } from 'vue';

export const useTaskStore = defineStore('tasks', () => {
    const tasks = ref([]);
    const users = ref([]);
    const myEarnings = ref(0);
    const isLoading = ref(false);
    const error = ref(null);

    // API URL
    const API_BASE_URL = 'http://atwtask.ru'; // Замените на URL вашего бэкенда

    // Async actions
    const fetchTasks = async (userId) => {
        isLoading.value = true;
        error.value = null;
        try {
            const response = await fetch(`${API_BASE_URL}/tasks/my/${userId}`);
            if (!response.ok) {
                throw new Error('Failed to fetch tasks');
            }
            tasks.value = await response.json();
        } catch (err) {
            error.value = err.message;
        } finally {
            isLoading.value = false;
        }
    };

    const fetchAllUsers = async () => {
        isLoading.value = true;
        error.value = null;
        try {
            const response = await fetch(`${API_BASE_URL}/users/`);
            if (!response.ok) {
                throw new Error('Failed to fetch users');
            }
            users.value = await response.json();
        } catch (err) {
            error.value = err.message;
        } finally {
            isLoading.value = false;
        }
    };

    const fetchTaskExchange = async () => {
        isLoading.value = true;
        error.value = null;
        try {
            const response = await fetch(`${API_BASE_URL}/tasks/exchange/`);
            if (!response.ok) {
                throw new Error('Failed to fetch task exchange');
            }
            tasks.value = await response.json();
        } catch (err) {
            error.value = err.message;
        } finally {
            isLoading.value = false;
        }
    };

    const createTask = async (taskData) => {
        isLoading.value = true;
        error.value = null;
        try {
            const response = await fetch(`${API_BASE_URL}/tasks/`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(taskData)
            });
            if (!response.ok) {
                throw new Error('Failed to create task');
            }
            const newTask = await response.json();
            // Optional: add the new task to the local state
            tasks.value.push(newTask);
            return newTask;
        } catch (err) {
            error.value = err.message;
        } finally {
            isLoading.value = false;
        }
    };

    return {
        tasks,
        users,
        myEarnings,
        isLoading,
        error,
        fetchTasks,
        fetchAllUsers,
        fetchTaskExchange,
        createTask
    };
});

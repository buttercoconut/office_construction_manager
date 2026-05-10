<template>
  <div class="dashboard">
    <h1>프로젝트 대시보드</h1>
    <GanttChart :tasks="tasks" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import GanttChart from '@/components/GanttChart.vue';
import { fetchProjectTasks } from '@/api/project';

const tasks = ref([]);

onMounted(async () => {
  const data = await fetchProjectTasks();
  tasks.value = data;
});
</script>

<style scoped>
.dashboard {
  padding: 20px;
}
</style>

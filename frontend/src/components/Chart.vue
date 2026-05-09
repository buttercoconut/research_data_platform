<template>
  <div class="chart-container">
    <Bar :chart-data="chartData" :options="options" />
  </div>
</template>

<script setup lang="ts">
import { Bar } from 'vue-chartjs'
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend } from 'chart.js'
import { defineProps } from 'vue'

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend)

const props = defineProps<{
  chartData: any
}>()

const options = {
  responsive: true,
  plugins: {
    legend: {
      position: 'top' as const
    },
    title: {
      display: true,
      text: 'Dataset Experiment Distribution'
    }
  }
}
</script>

<style scoped>
.chart-container {
  width: 100%;
  max-width: 800px;
  margin: 20px auto;
}
</style>

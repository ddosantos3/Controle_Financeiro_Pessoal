<template>
  <div class="panel rounded-2xl p-5">
    <div class="flex items-center justify-between">
      <p class="text-sm font-semibold text-text">Evolucao financeira</p>
      <span class="chip">Receita vs Despesa</span>
    </div>
    <div ref="chartRef" class="mt-4 h-64 w-full"></div>
  </div>
</template>

<script setup>
import { onBeforeUnmount, onMounted, ref, watch } from "vue";
import * as echarts from "echarts";

const props = defineProps({
  series: { type: Array, default: () => [] },
});

const chartRef = ref(null);
let chartInstance;
let observer;

function buildOptions() {
  const labels = props.series.map((item) => item.label);
  const income = props.series.map((item) => item.income);
  const expense = props.series.map((item) => item.expense);

  return {
    grid: { left: 52, right: 24, top: 20, bottom: 28, containLabel: true },
    tooltip: { trigger: "axis" },
    xAxis: {
      type: "category",
      data: labels,
      axisLine: { lineStyle: { color: "#1f2a28" } },
      axisLabel: { color: "#9aa6a8" },
    },
    yAxis: {
      type: "value",
      axisLine: { show: false },
      splitLine: { lineStyle: { color: "#1f2a28" } },
      axisLabel: { color: "#9aa6a8" },
    },
    series: [
      {
        name: "Receita",
        type: "bar",
        data: income,
        barWidth: 18,
        itemStyle: { color: "#00F668", borderRadius: [8, 8, 0, 0] },
      },
      {
        name: "Despesa",
        type: "bar",
        data: expense,
        barWidth: 18,
        itemStyle: { color: "#295758", borderRadius: [8, 8, 0, 0] },
      },
    ],
  };
}

function renderChart() {
  if (!chartInstance && chartRef.value) {
    chartInstance = echarts.init(chartRef.value);
  }
  if (chartInstance) {
    chartInstance.setOption(buildOptions());
  }
}

onMounted(() => {
  renderChart();
  observer = new ResizeObserver(() => chartInstance?.resize());
  if (chartRef.value) {
    observer.observe(chartRef.value);
  }
});

onBeforeUnmount(() => {
  observer?.disconnect();
  chartInstance?.dispose();
});

watch(
  () => props.series,
  () => {
    renderChart();
  },
  { deep: true }
);
</script>

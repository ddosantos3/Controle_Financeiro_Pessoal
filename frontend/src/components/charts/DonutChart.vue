<template>
  <div class="panel rounded-2xl p-5">
    <div class="flex items-center justify-between">
      <p class="text-sm font-semibold text-text">Gastos por categoria</p>
      <span class="chip">Donut</span>
    </div>
    <div class="mt-4 flex flex-col gap-4 lg:flex-row lg:items-center">
      <div ref="chartRef" class="h-52 w-full lg:w-1/2"></div>
      <div class="space-y-3">
        <div v-for="item in items" :key="item.name" class="flex items-center gap-3 text-sm text-text">
          <span class="h-3 w-3 rounded-full" :style="{ backgroundColor: item.color || '#00F668' }"></span>
          <span class="flex-1">{{ item.name }}</span>
          <span class="text-muted">{{ formatCurrency(item.value) }}</span>
        </div>
        <div v-if="items.length === 0" class="text-xs text-muted">Sem dados de categoria.</div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onBeforeUnmount, onMounted, ref, watch } from "vue";
import * as echarts from "echarts";
import { formatCurrency } from "../../utils/formatters";

const props = defineProps({
  items: { type: Array, default: () => [] },
});

const chartRef = ref(null);
let chartInstance;
let observer;

function buildOptions() {
  return {
    tooltip: { trigger: "item" },
    series: [
      {
        type: "pie",
        radius: ["55%", "80%"],
        avoidLabelOverlap: true,
        itemStyle: {
          borderRadius: 10,
          borderColor: "rgba(3, 9, 8, 0.45)",
          borderWidth: 2,
        },
        label: { show: false },
        data: props.items.map((item) => ({
          value: item.value,
          name: item.name,
          itemStyle: { color: item.color || "#00F668" },
        })),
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
  () => props.items,
  () => {
    renderChart();
  },
  { deep: true }
);
</script>

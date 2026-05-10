<template>
  <div class="gantt-container">
    <svg ref="svg" :width="width" :height="height"></svg>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import * as d3 from 'd3';

const props = defineProps({
  tasks: {
    type: Array,
    required: true,
  },
});

const svg = ref(null);
const width = 800;
const height = 400;

const drawGantt = () => {
  const data = props.tasks;
  const svgEl = d3.select(svg.value);
  svgEl.selectAll('*').remove();

  const x = d3.scaleTime()
    .domain([new Date(d3.min(data, d => d.start)), new Date(d3.max(data, d => d.end))])
    .range([50, width - 50]);

  const y = d3.scaleBand()
    .domain(data.map(d => d.name))
    .range([50, height - 50])
    .padding(0.1);

  svgEl.append('g')
    .attr('transform', `translate(0,0)`)
    .call(d3.axisLeft(y));

  svgEl.append('g')
    .attr('transform', `translate(0,${height - 50})`)
    .call(d3.axisBottom(x).ticks(d3.timeDay.every(1)).tickFormat(d3.timeFormat('%b %d')));

  svgEl.selectAll('.bar')
    .data(data)
    .enter()
    .append('rect')
    .attr('class', 'bar')
    .attr('x', d => x(new Date(d.start)))
    .attr('y', d => y(d.name))
    .attr('width', d => x(new Date(d.end)) - x(new Date(d.start)))
    .attr('height', y.bandwidth())
    .attr('fill', '#69b3a2');
};

onMounted(drawGantt);
watch(() => props.tasks, drawGantt, { deep: true });
</script>

<style scoped>
.gantt-container {
  overflow-x: auto;
}
</style>

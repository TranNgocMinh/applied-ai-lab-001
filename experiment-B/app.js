'use strict';

// The HTML table is the single source of mock data. No persistence or network.
const searchInput = document.getElementById('search');
const serviceFilter = document.getElementById('service');
const statusFilter = document.getElementById('status');
const resetButton = document.getElementById('reset');
const resultCount = document.getElementById('result-count');
const emptyState = document.getElementById('empty');
const table = document.getElementById('requests');
const requests = Array.from(table.tBodies[0].rows, row => {
  const value = column => row.querySelector(`[headers="h-${column}"] .value`).textContent.trim();
  return { row, id: value('id'), customer: value('name'), service: value('service'), status: value('status') };
});

function normalizeSearch(value) {
  return value.trim().normalize('NFC').toLocaleLowerCase('vi');
}

function applyFilters() {
  const query = normalizeSearch(searchInput.value);
  const service = serviceFilter.value;
  const status = statusFilter.value;
  let count = 0;

  for (const request of requests) {
    const matchesSearch = normalizeSearch(request.id).includes(query) ||
      normalizeSearch(request.customer).includes(query);
    const matchesService = !service || request.service === service;
    const matchesStatus = !status || request.status === status;
    const visible = matchesSearch && matchesService && matchesStatus;
    request.row.hidden = !visible;
    if (visible) count += 1;
  }

  resultCount.textContent = `Hiển thị ${count}/${requests.length} yêu cầu`;
  table.hidden = count === 0;
  emptyState.hidden = count !== 0;
}

function resetFilters() {
  searchInput.value = '';
  serviceFilter.value = '';
  statusFilter.value = '';
  applyFilters();
}

searchInput.addEventListener('input', applyFilters);
serviceFilter.addEventListener('change', applyFilters);
statusFilter.addEventListener('change', applyFilters);
resetButton.addEventListener('click', resetFilters);
applyFilters();
document.getElementById('filters').disabled = false;

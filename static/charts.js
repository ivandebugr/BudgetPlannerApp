/* ── Chart.js Dark Theme Defaults ────────────────────────────────── */
const COLORS = {
    bg: '#0f172a',
    card: '#1e293b',
    border: '#334155',
    text: '#e2e8f0',
    muted: '#64748b',
    green: '#22c55e',
    blue: '#3b82f6',
    orange: '#f97316',
    purple: '#8b5cf6',
    pink: '#ec4899',
    red: '#ef4444',
};

const CATEGORY_COLORS = [
    COLORS.blue, COLORS.green, COLORS.orange, COLORS.purple,
    COLORS.pink, COLORS.red, '#06b6d4', '#eab308', '#a855f7', '#f43f5e',
    '#14b8a6', '#6366f1', '#84cc16',
];

/* Apply dark defaults globally */
Chart.defaults.color = COLORS.muted;
Chart.defaults.borderColor = COLORS.border;
Chart.defaults.font.family = '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif';

/* ── Spending by Category (horizontal bar) ──────────────────────── */
function renderSpendingChart(canvasId, categories) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    const targets = {
        'Gas': 120, 'Groceries': 130, 'Amazon Shopping': 50,
        'Fast Food': 0, 'Cafes': 0,
    };

    const labels = Object.keys(categories);
    const actuals = Object.values(categories);
    const targetData = labels.map(l => targets[l] || 0);

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [
                {
                    label: 'Actual',
                    data: actuals,
                    backgroundColor: CATEGORY_COLORS.slice(0, labels.length),
                    borderRadius: 6,
                    barPercentage: 0.7,
                },
                {
                    label: 'Target',
                    data: targetData,
                    backgroundColor: 'rgba(100,116,139,0.25)',
                    borderColor: COLORS.muted,
                    borderWidth: 1,
                    borderDash: [4, 4],
                    borderRadius: 6,
                    barPercentage: 0.7,
                },
            ],
        },
        options: {
            indexAxis: 'y',
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    labels: { color: COLORS.text, padding: 16 },
                },
                tooltip: {
                    backgroundColor: COLORS.card,
                    titleColor: COLORS.text,
                    bodyColor: COLORS.text,
                    borderColor: COLORS.border,
                    borderWidth: 1,
                    callbacks: {
                        label: (ctx) => `${ctx.dataset.label}: $${ctx.raw.toFixed(2)}`,
                    },
                },
            },
            scales: {
                x: {
                    grid: { color: COLORS.border },
                    ticks: { color: COLORS.muted, callback: v => '$' + v },
                },
                y: {
                    grid: { display: false },
                    ticks: { color: COLORS.text },
                },
            },
        },
    });
}

/* ── Monthly Spending Trend (line) ──────────────────────────────── */
function renderTrendChart(canvasId, byMonth) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    const labels = Object.keys(byMonth);
    const data = Object.values(byMonth);

    new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'Monthly Spending',
                data: data,
                borderColor: COLORS.blue,
                backgroundColor: 'rgba(59,130,246,0.1)',
                fill: true,
                tension: 0.3,
                pointBackgroundColor: COLORS.blue,
                pointBorderColor: COLORS.card,
                pointBorderWidth: 2,
                pointRadius: 5,
            }],
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false },
                tooltip: {
                    backgroundColor: COLORS.card,
                    titleColor: COLORS.text,
                    bodyColor: COLORS.text,
                    borderColor: COLORS.border,
                    borderWidth: 1,
                    callbacks: {
                        label: (ctx) => `$${ctx.raw.toFixed(2)}`,
                    },
                },
            },
            scales: {
                x: {
                    grid: { color: COLORS.border },
                    ticks: { color: COLORS.muted },
                },
                y: {
                    grid: { color: COLORS.border },
                    ticks: { color: COLORS.muted, callback: v => '$' + v },
                },
            },
        },
    });
}

/* ── Spending Breakdown (doughnut) ──────────────────────────────── */
function renderDoughnutChart(canvasId, categories) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    const labels = Object.keys(categories);
    const data = Object.values(categories);

    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: labels,
            datasets: [{
                data: data,
                backgroundColor: CATEGORY_COLORS.slice(0, labels.length),
                borderColor: COLORS.card,
                borderWidth: 3,
            }],
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '65%',
            plugins: {
                legend: {
                    position: 'right',
                    labels: {
                        color: COLORS.text,
                        padding: 12,
                        usePointStyle: true,
                        pointStyleWidth: 10,
                    },
                },
                tooltip: {
                    backgroundColor: COLORS.card,
                    titleColor: COLORS.text,
                    bodyColor: COLORS.text,
                    borderColor: COLORS.border,
                    borderWidth: 1,
                    callbacks: {
                        label: (ctx) => `${ctx.label}: $${ctx.raw.toFixed(2)}`,
                    },
                },
            },
        },
    });
}

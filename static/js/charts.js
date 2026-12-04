/**
 * KRISHI MITRA 360° - Chart Helper Scripts (Chart.js)
 */

window.renderMarketTrendChart = function(canvasId, labels, dataPoints, labelName) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: labelName || 'Modal Price (₹/Qtl)',
                data: dataPoints,
                borderColor: '#2e7d32',
                backgroundColor: 'rgba(46, 125, 50, 0.12)',
                fill: true,
                tension: 0.35,
                pointBackgroundColor: '#1b5e20',
                pointRadius: 4,
                pointHoverRadius: 6,
                borderWidth: 2.5
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            return `₹${context.parsed.y} / Quintal`;
                        }
                    }
                }
            },
            scales: {
                y: {
                    grid: { color: '#eef2ee' },
                    ticks: {
                        callback: function(val) { return '₹' + val; }
                    }
                },
                x: {
                    grid: { display: false }
                }
            }
        }
    });
};

window.renderExpenseDonutChart = function(canvasId, categories, amounts) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: categories,
            datasets: [{
                data: amounts,
                backgroundColor: [
                    '#2e7d32', '#43a047', '#66bb6a', '#81c784',
                    '#ff9800', '#fb8c00', '#f57c00', '#8d6e63'
                ],
                borderWidth: 2,
                borderColor: '#ffffff'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: { boxWidth: 12, font: { size: 11 } }
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            return ` ${context.label}: ₹${context.parsed.toLocaleString('en-IN')}`;
                        }
                    }
                }
            },
            cutout: '65%'
        }
    });
};

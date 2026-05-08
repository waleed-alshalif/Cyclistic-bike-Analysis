
Chart.defaults.color = '#94a3b8';
Chart.defaults.font.family = "'Outfit', sans-serif";

const ctxVolume = document.getElementById('volumeChart').getContext('2d');
new Chart(ctxVolume, {
    type: 'bar',
    data: {
        labels: analysisData.weeklyVolume.labels,
        datasets: [
            {
                label: 'Casual Riders',
                data: analysisData.weeklyVolume.casual,
                backgroundColor: 'rgba(244, 63, 94, 0.7)',
                borderColor: '#f43f5e',
                borderWidth: 1,
                borderRadius: 5
            },
            {
                label: 'Annual Members',
                data: analysisData.weeklyVolume.member,
                backgroundColor: 'rgba(16, 185, 129, 0.7)',
                borderColor: '#10b981',
                borderWidth: 1,
                borderRadius: 5
            }
        ]
    },
    options: {
        responsive: true,
        plugins: {
            legend: { position: 'top' }
        },
        scales: {
            y: {
                beginAtZero: true,
                grid: { color: 'rgba(255, 255, 255, 0.05)' }
            },
            x: {
                grid: { display: false }
            }
        }
    }
});

const ctxDuration = document.getElementById('durationChart').getContext('2d');
new Chart(ctxDuration, {
    type: 'line',
    data: {
        labels: analysisData.weeklyDuration.labels,
        datasets: [
            {
                label: 'Casual (Min)',
                data: analysisData.weeklyDuration.casual,
                borderColor: '#f43f5e',
                backgroundColor: 'rgba(244, 63, 94, 0.1)',
                tension: 0.4,
                fill: true,
                pointRadius: 4
            },
            {
                label: 'Member (Min)',
                data: analysisData.weeklyDuration.member,
                borderColor: '#10b981',
                backgroundColor: 'rgba(16, 185, 129, 0.1)',
                tension: 0.4,
                fill: true,
                pointRadius: 4
            }
        ]
    },
    options: {
        responsive: true,
        plugins: {
            legend: { position: 'top' }
        },
        scales: {
            y: {
                beginAtZero: true,
                grid: { color: 'rgba(255, 255, 255, 0.05)' }
            },
            x: {
                grid: { display: false }
            }
        }
    }
});

const ctxProportion = document.getElementById('proportionChart').getContext('2d');
new Chart(ctxProportion, {
    type: 'doughnut',
    data: {
        labels: ['Casual Riders', 'Annual Members'],
        datasets: [{
            data: [analysisData.totalRides.casual, analysisData.totalRides.member],
            backgroundColor: ['#f43f5e', '#10b981'],
            borderWidth: 0,
            hoverOffset: 10
        }]
    },
    options: {
        responsive: true,
        cutout: '70%',
        plugins: {
            legend: {
                position: 'bottom',
                labels: { padding: 20 }
            }
        }
    }
});

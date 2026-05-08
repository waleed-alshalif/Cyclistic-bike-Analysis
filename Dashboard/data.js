const analysisData = {
    totalRides: {
        casual: 2355130,
        member: 3496516
    },
    avgRideLength: {
        casual: 28.54,
        member: 12.52
    },
    weeklyVolume: {
        labels: ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'],
        casual: [388184, 275227, 272232, 284322, 318107, 349722, 467336],
        member: [401475, 483850, 543762, 556395, 560294, 496928, 453812]
    },
    weeklyDuration: {
        labels: ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'],
        casual: [33.50, 28.43, 25.38, 24.20, 24.73, 27.55, 32.29],
        member: [13.85, 12.00, 11.97, 11.90, 12.11, 12.38, 13.95]
    }
};
// analysisData is now globally available when this script is loaded via <script src="data.js"></script>

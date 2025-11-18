// Generate dynamic colors for chart
const generateColors = (count) => {
    const colors = [
        'rgba(255, 99, 132, 0.8)',   // Red
        'rgba(54, 162, 235, 0.8)',   // Blue
        'rgba(255, 206, 86, 0.8)',   // Yellow
        'rgba(75, 192, 192, 0.8)',   // Teal
        'rgba(153, 102, 255, 0.8)',  // Purple
        'rgba(255, 159, 64, 0.8)',   // Orange
        'rgba(199, 199, 199, 0.8)',  // Grey
        'rgba(83, 102, 255, 0.8)',   // Light Blue
        'rgba(255, 99, 255, 0.8)',   // Pink
        'rgba(99, 255, 132, 0.8)'    // Green
    ];
    return colors.slice(0, count);
};

const generateBorderColors = (count) => {
    const colors = [
        'rgba(255, 99, 132, 1)',
        'rgba(54, 162, 235, 1)',
        'rgba(255, 206, 86, 1)',
        'rgba(75, 192, 192, 1)',
        'rgba(153, 102, 255, 1)',
        'rgba(255, 159, 64, 1)',
        'rgba(199, 199, 199, 1)',
        'rgba(83, 102, 255, 1)',
        'rgba(255, 99, 255, 1)',
        'rgba(99, 255, 132, 1)'
    ];
    return colors.slice(0, count);
};

const renderCharts=(data,labels)=>{
    console.log('renderCharts called with data:', data, 'labels:', labels);
    
    const canvas = document.getElementById('myChart');
    if (!canvas) {
        console.error('Canvas element with id "myChart" not found');
        return;
    }
    
    const ctx = canvas.getContext('2d');
    if (!ctx) {
        console.error('Could not get 2D context from canvas');
        return;
    }
    
    // Check if Chart.js is loaded
    if (typeof Chart === 'undefined') {
        console.error('Chart.js is not loaded');
        return;
    }
    
    console.log('Creating chart...');
    try {
        var myChart = new Chart(ctx, {
            type: 'pie',
            data: {
                labels: labels,
                datasets: [{
                    label: 'Weekly book distribution',
                    data: data,
                    backgroundColor: generateColors(labels.length),
                    borderColor: generateBorderColors(labels.length),
                    borderWidth: 2
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    title: {
                        display: true,
                        text: 'Book Distribution by Category'
                    },
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
        console.log('Chart created successfully');
    } catch (error) {
        console.error('Error creating chart:', error);
    }
}

const getChartData=()=>{
    console.log('getChartData: fetching data from /expense_week');
    fetch('/expense_week')
        .then(res => {
            console.log('Response status:', res.status);
            if (!res.ok) {
                throw new Error(`HTTP error! status: ${res.status}`);
            }
            return res.json();
        })
        .then(results=>{
            console.log("API results:", results);
            const category_data = results.expense_category_data;
            
            if (!category_data || Object.keys(category_data).length === 0) {
                console.log('No chart data available - user may not be logged in or no data exists');
                // Display a message or fallback chart
                const canvas = document.getElementById('myChart');
                if (canvas) {
                    const ctx = canvas.getContext('2d');
                    ctx.font = "16px Arial";
                    ctx.fillStyle = "#666";
                    ctx.textAlign = "center";
                    ctx.fillText("Please log in to view charts", canvas.width/2, canvas.height/2);
                }
                return;
            }
            
            const [labels, data] = [Object.keys(category_data), Object.values(category_data)];
            console.log('Chart labels:', labels, 'Chart data:', data);
            renderCharts(data, labels);
        })
        .catch(error => {
            console.error('Error fetching chart data:', error);
            // Display error message on canvas
            const canvas = document.getElementById('myChart');
            if (canvas) {
                const ctx = canvas.getContext('2d');
                ctx.font = "14px Arial";
                ctx.fillStyle = "#ff0000";
                ctx.textAlign = "center";
                ctx.fillText("Error loading chart data", canvas.width/2, canvas.height/2);
            }
        });
};

document.addEventListener('DOMContentLoaded', function() {
    getChartData();
});

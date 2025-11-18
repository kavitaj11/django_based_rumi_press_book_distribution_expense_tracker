// Generate dynamic colors for chart - Updated Nov 17, 2025
const generateColors = (count) => {
    console.log(`Generating ${count} colors for yearly chart`);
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
    const selectedColors = colors.slice(0, count);
    console.log('Selected colors:', selectedColors);
    return selectedColors;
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
    console.log('info.js renderCharts called with data:', data, 'labels:', labels);
    
    const canvas = document.getElementById('myChart');
    if (!canvas) {
        console.error('Canvas element with id "myChart" not found in info.js');
        return;
    }
    
    const ctx = canvas.getContext('2d');
    if (!ctx) {
        console.error('Could not get 2D context from canvas');
        return;
    }
    
    if (typeof Chart === 'undefined') {
        console.error('Chart.js is not loaded');
        return;
    }
    
    console.log('Creating yearly chart...');
    try {
        var myChart = new Chart(ctx, {
            type: 'pie',
            data: {
                labels: labels,
                datasets: [{
                    label: 'Yearly book distribution',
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
                        text: 'Yearly Book Distribution by Category'
                    },
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
        console.log('Yearly chart created successfully');
    } catch (error) {
        console.error('Error creating yearly chart:', error);
    }
}

const getChartData=()=>{
    console.log('info.js getChartData: fetching data from /info_year');
    fetch('/info_year')
        .then(res => {
            console.log('Info response status:', res.status);
            if (!res.ok) {
                throw new Error(`HTTP error! status: ${res.status}`);
            }
            return res.json();
        })
        .then(results=>{
            console.log("Info API results:", results);
            const category_data = results.expense_category_data;
            
            if (!category_data || Object.keys(category_data).length === 0) {
                console.log('No yearly chart data available');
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
            console.log('Yearly chart labels:', labels, 'data:', data);
            renderCharts(data, labels);
        })
        .catch(error => {
            console.error('Error fetching yearly chart data:', error);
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
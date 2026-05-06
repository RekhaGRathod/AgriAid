function showSection(sectionId) {
    // Hide all sections
    document.querySelectorAll('main section').forEach(section => {
        section.classList.add('hidden');
        section.classList.remove('active');
    });
    
    // Show target section
    const target = document.getElementById(sectionId);
    target.classList.remove('hidden');
    target.classList.add('active');

    // Update nav links
    document.querySelectorAll('.nav-links li').forEach(li => li.classList.remove('active'));
    // Find matching link (this is a bit hacky, better to use data attributes)
    const links = document.querySelectorAll('.nav-links li');
    if(sectionId === 'dashboard') links[0].classList.add('active');
    if(sectionId === 'crop-rec') links[1].classList.add('active');
    if(sectionId === 'fert-rec') links[2].classList.add('active');
    if(sectionId === 'price-pred') links[3].classList.add('active');
    if(sectionId === 'chatbot') links[4].classList.add('active');
}

// Chatbot functionality
async function sendMessage() {
    const input = document.getElementById('chatInput');
    const window = document.getElementById('chatWindow');
    const query = input.value.trim();
    
    if(!query) return;

    // Add user message
    const userMsg = document.createElement('div');
    userMsg.className = 'msg user';
    userMsg.innerText = query;
    window.appendChild(userMsg);
    input.value = '';

    // Scroll to bottom
    window.scrollTop = window.scrollHeight;

    // Send to backend
    try {
        const response = await fetch('/chatbot', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({query: query})
        });
        const data = await response.json();
        
        const botMsg = document.createElement('div');
        botMsg.className = 'msg bot';
        botMsg.innerText = data.response;
        window.appendChild(botMsg);
    } catch (e) {
        console.error(e);
    }
    
    window.scrollTop = window.scrollHeight;
}

// Form handling
document.getElementById('cropForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const formData = new FormData(e.target);
    const data = Object.fromEntries(formData.entries());
    
    try {
        const response = await fetch('/crop_recommendation', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(data)
        });
        const result = await response.json();
        document.getElementById('cropResult').innerHTML = `<h3>Recommended Crop: <span class="accent">${result.recommendation}</span></h3>`;
    } catch (e) {
        console.error(e);
    }
});

// Fertilizer Form
document.getElementById('fertForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const formData = new FormData(e.target);
    const data = Object.fromEntries(formData.entries());
    
    try {
        const response = await fetch('/fertilizer_recommendation', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(data)
        });
        const result = await response.json();
        document.getElementById('fertResult').innerHTML = `<h3>Recommended Fertilizer: <span class="accent">${result.recommendation}</span></h3>`;
    } catch (e) {
        console.error(e);
    }
});

// Price Prediction
let priceChart = null;
async function predictPrice() {
    const crop = document.getElementById('cropSelect').value;
    try {
        const response = await fetch('/price_prediction', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({crop_name: crop})
        });
        const data = await response.json();
        
        renderChart(data.prediction);
    } catch (e) {
        console.error(e);
    }
}

function renderChart(prices) {
    const ctx = document.getElementById('priceChart').getContext('2d');
    if(priceChart) priceChart.destroy();
    
    priceChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: ['Current', 'Next Month', '3 Months', '6 Months', '12 Months'],
            datasets: [{
                label: 'Predicted WPI',
                data: prices,
                borderColor: '#2ecc71',
                backgroundColor: 'rgba(46, 204, 113, 0.2)',
                fill: true,
                tension: 0.4
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: { labels: { color: 'white' } }
            },
            scales: {
                y: { ticks: { color: 'white' } },
                x: { ticks: { color: 'white' } }
            }
        }
    });
}

document.addEventListener("DOMContentLoaded", () => {
    const searchBtn = document.getElementById("search-btn");
    const tickerInput = document.getElementById("ticker-input");
    let stockChart;

    searchBtn.addEventListener("click", () => {
        const ticker = tickerInput.value;
        if (!ticker) return;

        fetch(`/get_stock_data?ticker=${ticker}`)
            .then(res => res.json())
            .then(data => {
                if (data.error) {
                    alert(data.error);
                    return;
                }

                // 1. Update Text Data
                document.getElementById("stock-symbol").innerText = data.symbol;
                document.getElementById("current-price").innerText = `$${data.current_price}`;
                document.getElementById("open").innerText = data.open;
                document.getElementById("high").innerText = data.high;
                document.getElementById("low").innerText = data.low;
                document.getElementById("volume").innerText = data.volume.toLocaleString();

                // 2. Update Chart
                const ctx = document.getElementById('stock-chart').getContext('2d');

                // If a chart already exists, destroy it before making a new one
                if (stockChart) stockChart.destroy();

                stockChart = new Chart(ctx, {
                    type: 'line',
                    data: {
                        labels: data.dates, // Dates from Python
                        datasets: [{
                            label: `${data.symbol} Price (Last 1 Month)`,
                            data: data.prices, // Prices from Python
                            borderColor: '#007bff',
                            tension: 0.1,
                            fill: false
                        }]
                    }
                });
            })
            .catch(err => console.error(err));
    });
});
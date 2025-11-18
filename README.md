# Stock Price Tracker

A modern, responsive web application for tracking real-time stock prices with interactive charts and comprehensive market data. Built with Flask backend and vanilla JavaScript frontend.

## Features

- 🔍 **Smart Stock Search**: Search stocks by company name or ticker symbol
- 📊 **Interactive Charts**: Beautiful, responsive price charts using ApexCharts
- ⏱️ **Multiple Timeframes**: View stock data for 1D, 5D, 1M, 6M, YTD, 1Y, or Max period
- 💹 **Real-time Data**: Get current price, open, high, low, volume, and price changes
- 🎨 **Dark Mode**: Toggle between light and dark themes
- ⚡ **Caching**: Built-in caching system to reduce API calls and improve performance
- 📱 **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3 (Tailwind CSS), JavaScript
- **Charts**: ApexCharts
- **Data Source**: Yahoo Finance API (via yfinance library)

## Installation

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/HamzaShahzad42/StockPriceTracker.git
   cd StockPriceTracker
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:5000` to view the application

## Usage

1. Enter a company name (e.g., "Apple") or ticker symbol (e.g., "AAPL") in the search box
2. Click "Search" or press Enter
3. View the stock data including:
   - Current price and daily change
   - Open, High, Low, and Volume
   - Interactive price chart
4. Use the timeframe buttons (1D, 5D, 1M, etc.) to view different time periods
5. Toggle dark mode using the theme button in the header

## Project Structure

```
StockPriceTracker/
├── app.py              # Flask backend server
├── index.html          # Frontend HTML with embedded JavaScript
├── app.js              # Additional JavaScript (if needed)
├── requirements.txt    # Python dependencies
├── README.md          # Project documentation
└── venv/              # Virtual environment (not committed)
```

## API Endpoints

- `GET /search_ticker?query=<company_name>` - Search for a stock ticker by company name
- `GET /get_stock_data?ticker=<symbol>&period=<period>` - Get stock data for a given ticker and time period

## Features in Detail

### Caching System
The application implements a 60-second cache to reduce API calls and improve response times. Stock data is cached based on ticker symbol and time period.

### Error Handling
Robust error handling for:
- Invalid ticker symbols
- Network errors
- Missing data
- Delisted stocks

### Responsive Design
- Mobile-first approach
- Tailwind CSS for styling
- Smooth animations and transitions
- Custom scrollbar styling

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Author

**Hamza Shahzad**
- GitHub: [@HamzaShahzad42](https://github.com/HamzaShahzad42)

## Acknowledgments

- [yfinance](https://github.com/ranaroussi/yfinance) for Yahoo Finance data
- [Flask](https://flask.palletsprojects.com/) for the web framework
- [ApexCharts](https://apexcharts.com/) for beautiful charts
- [Tailwind CSS](https://tailwindcss.com/) for styling


# 📈 Stock Ticker Data Scraper

A Python application that fetches comprehensive stock market data from the Polygon.io API and exports it to CSV format. This tool retrieves metadata for all active stock tickers in the US market, including exchange information, identifiers, and security types.

## 🌟 Features

- **Automated Data Collection**: Fetches all active US stock tickers via Polygon.io REST API
- **Pagination Handling**: Automatically processes paginated API responses (1000 tickers per request)
- **CSV Export**: Saves complete ticker metadata to a structured CSV file
- **Comprehensive Data**: Collects ticker symbols, company names, exchanges, security types, and more

## 📊 Data Fields Collected

Each stock ticker includes the following information:

| Field | Description |
|-------|-------------|
| `ticker` | Stock symbol (e.g., AAPL, TSLA, GOOGL) |
| `name` | Company or security name |
| `market` | Market type (stocks) |
| `locale` | Geographic locale (us) |
| `primary_exchange` | Primary exchange code (XNAS, XNYS, etc.) |
| `type` | Security type (CS=Common Stock, ETF, ADRC, etc.) |
| `active` | Whether the ticker is currently active |
| `currency_name` | Trading currency |
| `cik` | SEC Central Index Key |
| `composite_figi` | Financial Instrument Global Identifier |
| `share_class_figi` | Share class FIGI |
| `last_updated_utc` | Last update timestamp |

## 🚀 Getting Started

### Prerequisites

- Python 3.11 or higher
- Polygon.io API key ([Get one here](https://polygon.io))

### Installation

1. **Clone or download this repository**

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv myenv
   ```

3. **Activate the virtual environment**
   
   **Windows (PowerShell):**
   ```powershell
   .\myenv\Scripts\Activate.ps1
   ```
   
   **Windows (Command Prompt):**
   ```cmd
   myenv\Scripts\activate.bat
   ```
   
   **macOS/Linux:**
   ```bash
   source myenv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up your environment variables**
   
   Create a `.env` file in the project root:
   ```env
   POLYGON_API_KEY=your_api_key_here
   ```

## 💻 Usage

Run the script to fetch all stock tickers:

```bash
python script.py
```

### Expected Output

```
🔍 Fetching stock tickers from Polygon.io...
Fetching... (Total so far: 0)
Fetching... (Total so far: 1000)
Fetching... (Total so far: 2000)
...
📊 Found 15420 tickers
💾 Saving to CSV...
✅ Done! Saved to stock_tickers.csv
📄 First ticker: A - Agilent Technologies Inc.
```

The script will create `stock_tickers.csv` containing all the fetched data.

## 📁 Project Structure

```
stock-trading-python-app/
├── script.py              # Main application script
├── stock_tickers.csv      # Generated output file
├── requirements.txt       # Python dependencies
├── .env                   # API keys (not tracked in git)
├── .gitignore            # Git ignore rules
├── myenv/                # Virtual environment (not tracked in git)
└── README.md             # This file
```

## 🔑 API Key Setup

1. Sign up for a free account at [Polygon.io](https://polygon.io)
2. Navigate to your dashboard to get your API key
3. Add the key to your `.env` file as shown above
4. **Free tier limits**: Check Polygon.io's current rate limits and quotas

## 🛠️ Dependencies

- `requests==2.32.5` - HTTP library for API requests
- `python-dotenv` - Environment variable management
- `openai==0.28.1` - (Currently unused, can be removed if not needed)

## 📝 Notes

- The script fetches **active stocks only** from the US market
- API calls are paginated with 1000 results per request
- Output file is overwritten on each run
- Progress is displayed in the console during execution

## 🔒 Security

- Never commit your `.env` file to version control
- Keep your API key confidential
- The `.gitignore` file is configured to exclude sensitive files

## 🐛 Troubleshooting

**API Key Error:**
- Ensure your `.env` file exists and contains a valid `POLYGON_API_KEY`
- Check that the `.env` file is in the same directory as `script.py`

**Network Errors:**
- Verify your internet connection
- Check if Polygon.io API is accessible
- Review rate limits on your API plan

**Import Errors:**
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

## 📈 Future Enhancements

Potential features to add:
- Real-time stock price monitoring
- Historical price data fetching
- Technical analysis indicators
- Portfolio tracking
- Web dashboard interface
- Database integration
- Automated alerts and notifications

## 📄 License

This project is open source and available for educational and personal use.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

---

**Disclaimer**: This tool is for informational purposes only. Always do your own research before making investment decisions.

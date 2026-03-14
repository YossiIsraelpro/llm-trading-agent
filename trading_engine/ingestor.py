class MarketIngestor:
    """Handles real-time market data normalization and ingestion."""
    def __init__(self, exchange="binance"):
        self.exchange = exchange
        print(f"Ingestor connected to {exchange}")

    def fetch_latest(self, symbol="BTCUSDT"):
        # Simulated data fetch
        return {"symbol": symbol, "price": 65000.0, "timestamp": 123456789}

if __name__ == "__main__":
    ingestor = MarketIngestor()
    print(ingestor.fetch_latest())

# LLM Trading Agent Framework

![Trading](https://img.shields.io/badge/Task-Algorithmic%20Trading-blue.svg)
![LLM](https://img.shields.io/badge/AI-LLM%20Reasoning-orange.svg)
![RL](https://img.shields.io/badge/Reinforcement%20Learning-PPO-green.svg)

An advanced framework for algorithmic trading that combines the reasoning capabilities of Large Language Models (LLMs) with the decision-making prowess of Reinforcement Learning (RL). This system ingests real-time market data, generates high-conviction trading signals using LLM-based sentiment and technical analysis, and executes trades through an RL-optimized execution engine.

## 🌟 Key Features

- **Market Data Ingestion**: Real-time pipeline for fetching and normalizing OHLCV data and social sentiment.
- **LLM Signal Generation**: Multi-agent reasoning loop to interpret complex market news and technical indicators.
- **RL Trading Agent**: Deep Reinforcement Learning models (e.g., PPO, DDPG) for optimal position sizing and execution.
- **Performance Analytics**: Comprehensive portfolio tracking, including Sharpe ratio, drawdown analysis, and trade logs.

## 🏗️ System Components

1.  **Ingestor**: Connects to WebSockets (e.g., Binance, Alpaca) for live data streaming.
2.  **Reasoning Engine**: Uses GPT-4o/Claude-3 to synthesize news and technical data into a trade thesis.
3.  **Policy Network**: An RL agent that acts on the thesis to manage the active portfolio.
4.  **Analytics Dashboard**: Visual summary of agent performance and historical equity curves.

## 📂 Repository Structure

- `trading_engine/`: Core execution and data ingestion logic.
- `agents/`: RL policy networks and LLM reasoning prompts.
- `api/`: FastAPI service for monitoring and manual intervention.
- `data/`: Storage for historical backtesting datasets.
- `configs/`: Trading pairs, risk parameters, and API configurations.

---
*Developed by Yossi Israel | AI Lead & Senior ML Engineer*

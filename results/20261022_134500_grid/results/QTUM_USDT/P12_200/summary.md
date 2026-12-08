# EMA Hourly Continuation — QTUM/USDT P12_200

**Symbol:** QTUM/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 88 |
| net_profit_factor | 1.1154 |
| net_win_rate | 0.5909 |
| gross_profit_factor | 1.4505 |
| gross_win_rate | 0.5909 |
| sharpe_ratio | 0.4785 |
| sortino_ratio | 0.0881 |
| max_drawdown | 0.1127 |
| cagr | 0.0362 |
| net_avg_win | 92.8702 |
| net_avg_loss | -120.2705 |
| avg_hold_time_bars | 117.8295 |
| exposure | 0.8641 |

Decision label: exploratory signal


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — HMSTR/USDT P100_200

**Symbol:** HMSTR/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 239 |
| net_profit_factor | 0.5819 |
| net_win_rate | 0.4854 |
| gross_profit_factor | 0.9644 |
| gross_win_rate | 0.4937 |
| sharpe_ratio | -3.4095 |
| sortino_ratio | -1.0025 |
| max_drawdown | 0.4999 |
| cagr | -0.3840 |
| net_avg_win | 58.1987 |
| net_avg_loss | -94.3241 |
| avg_hold_time_bars | 7.6444 |
| exposure | 0.1522 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

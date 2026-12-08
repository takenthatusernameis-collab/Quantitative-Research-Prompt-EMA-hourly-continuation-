# EMA Hourly Continuation — TLM/USDT P100_200

**Symbol:** TLM/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 277 |
| net_profit_factor | 0.4857 |
| net_win_rate | 0.4368 |
| gross_profit_factor | 0.7906 |
| gross_win_rate | 0.4477 |
| sharpe_ratio | -4.7600 |
| sortino_ratio | -1.5139 |
| max_drawdown | 0.6337 |
| cagr | -0.5102 |
| net_avg_win | 48.9273 |
| net_avg_loss | -78.1299 |
| avg_hold_time_bars | 8.0939 |
| exposure | 0.1853 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

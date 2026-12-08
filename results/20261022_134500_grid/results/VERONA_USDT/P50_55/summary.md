# EMA Hourly Continuation — VERONA/USDT P50_55

**Symbol:** VERONA/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 320 |
| net_profit_factor | 0.1726 |
| net_win_rate | 0.3094 |
| gross_profit_factor | 0.5771 |
| gross_win_rate | 0.3906 |
| sharpe_ratio | -10.7900 |
| sortino_ratio | -3.8644 |
| max_drawdown | 0.9382 |
| cagr | -0.8687 |
| net_avg_win | 19.7721 |
| net_avg_loss | -51.3029 |
| avg_hold_time_bars | 3.3375 |
| exposure | 0.0890 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

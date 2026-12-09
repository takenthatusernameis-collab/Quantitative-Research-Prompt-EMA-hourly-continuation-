# EMA Hourly Continuation — BRISE/USDT P8_89

**Symbol:** BRISE/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 562 |
| net_profit_factor | 0.4058 |
| net_win_rate | 0.3612 |
| gross_profit_factor | 0.5920 |
| gross_win_rate | 0.3612 |
| sharpe_ratio | -9.1012 |
| sortino_ratio | -4.1434 |
| max_drawdown | 0.9339 |
| cagr | -0.8580 |
| net_avg_win | 31.3205 |
| net_avg_loss | -43.6437 |
| avg_hold_time_bars | 12.9591 |
| exposure | 0.6069 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

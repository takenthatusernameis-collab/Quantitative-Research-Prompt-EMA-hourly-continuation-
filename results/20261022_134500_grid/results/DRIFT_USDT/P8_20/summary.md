# EMA Hourly Continuation — DRIFT/USDT P8_20

**Symbol:** DRIFT/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 834 |
| net_profit_factor | 0.5078 |
| net_win_rate | 0.4496 |
| gross_profit_factor | 0.9187 |
| gross_win_rate | 0.4652 |
| sharpe_ratio | -9.1906 |
| sortino_ratio | -5.0681 |
| max_drawdown | 0.9680 |
| cagr | -0.9156 |
| net_avg_win | 26.5792 |
| net_avg_loss | -42.7648 |
| avg_hold_time_bars | 3.5072 |
| exposure | 0.2437 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

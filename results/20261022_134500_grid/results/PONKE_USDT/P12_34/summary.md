# EMA Hourly Continuation — PONKE/USDT P12_34

**Symbol:** PONKE/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 799 |
| net_profit_factor | 0.4455 |
| net_win_rate | 0.3592 |
| gross_profit_factor | 0.7776 |
| gross_win_rate | 0.3755 |
| sharpe_ratio | -12.3152 |
| sortino_ratio | -6.6254 |
| max_drawdown | 0.9891 |
| cagr | -0.9616 |
| net_avg_win | 27.6845 |
| net_avg_loss | -34.8329 |
| avg_hold_time_bars | 4.1765 |
| exposure | 0.2758 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

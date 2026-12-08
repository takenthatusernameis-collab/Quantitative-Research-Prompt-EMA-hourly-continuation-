# EMA Hourly Continuation — ACS/USDT P8_200

**Symbol:** ACS/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 395 |
| net_profit_factor | 0.3754 |
| net_win_rate | 0.3570 |
| gross_profit_factor | 0.5446 |
| gross_win_rate | 0.3646 |
| sharpe_ratio | -7.8576 |
| sortino_ratio | -2.9488 |
| max_drawdown | 0.8629 |
| cagr | -0.7628 |
| net_avg_win | 36.7814 |
| net_avg_loss | -54.3916 |
| avg_hold_time_bars | 21.2025 |
| exposure | 0.6922 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

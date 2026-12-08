# EMA Hourly Continuation — SYRUP/USDT P8_26

**Symbol:** SYRUP/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 793 |
| net_profit_factor | 0.4586 |
| net_win_rate | 0.4527 |
| gross_profit_factor | 0.8502 |
| gross_win_rate | 0.4653 |
| sharpe_ratio | -8.8912 |
| sortino_ratio | -4.7343 |
| max_drawdown | 0.9631 |
| cagr | -0.9035 |
| net_avg_win | 22.6576 |
| net_avg_loss | -40.8715 |
| avg_hold_time_bars | 4.6658 |
| exposure | 0.3058 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

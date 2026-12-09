# EMA Hourly Continuation — WILD/USDT P21_89

**Symbol:** WILD/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 408 |
| net_profit_factor | 0.6542 |
| net_win_rate | 0.4510 |
| gross_profit_factor | 0.8830 |
| gross_win_rate | 0.4534 |
| sharpe_ratio | -4.0741 |
| sortino_ratio | -1.5737 |
| max_drawdown | 0.6341 |
| cagr | -0.5190 |
| net_avg_win | 65.0791 |
| net_avg_loss | -81.7193 |
| avg_hold_time_bars | 10.7402 |
| exposure | 0.3652 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

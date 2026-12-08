# EMA Hourly Continuation — AGI/USDT P21_26

**Symbol:** AGI/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 538 |
| net_profit_factor | 0.2302 |
| net_win_rate | 0.4033 |
| gross_profit_factor | 0.8087 |
| gross_win_rate | 0.4368 |
| sharpe_ratio | -11.2784 |
| sortino_ratio | -5.0683 |
| max_drawdown | 0.9729 |
| cagr | -0.9281 |
| net_avg_win | 13.4079 |
| net_avg_loss | -39.3702 |
| avg_hold_time_bars | 3.8086 |
| exposure | 0.1708 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

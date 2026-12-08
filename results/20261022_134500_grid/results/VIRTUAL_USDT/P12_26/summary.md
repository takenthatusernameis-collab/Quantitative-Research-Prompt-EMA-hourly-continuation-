# EMA Hourly Continuation — VIRTUAL/USDT P12_26

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 767 |
| net_profit_factor | 0.3922 |
| net_win_rate | 0.4394 |
| gross_profit_factor | 0.7835 |
| gross_win_rate | 0.4550 |
| sharpe_ratio | -10.0705 |
| sortino_ratio | -5.3076 |
| max_drawdown | 0.9746 |
| cagr | -0.9292 |
| net_avg_win | 18.6504 |
| net_avg_loss | -37.2718 |
| avg_hold_time_bars | 2.9961 |
| exposure | 0.1899 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

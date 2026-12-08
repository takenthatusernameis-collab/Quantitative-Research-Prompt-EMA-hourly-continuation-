# EMA Hourly Continuation — MAVIA/USDT P12_20

**Symbol:** MAVIA/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 913 |
| net_profit_factor | 0.3141 |
| net_win_rate | 0.3746 |
| gross_profit_factor | 0.6826 |
| gross_win_rate | 0.4118 |
| sharpe_ratio | -14.9951 |
| sortino_ratio | -8.7269 |
| max_drawdown | 0.9980 |
| cagr | -0.9891 |
| net_avg_win | 13.3606 |
| net_avg_loss | -25.4793 |
| avg_hold_time_bars | 2.5257 |
| exposure | 0.1922 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

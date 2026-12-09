# EMA Hourly Continuation — LMWR/USDT P20_34

**Symbol:** LMWR/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 699 |
| net_profit_factor | 0.2716 |
| net_win_rate | 0.3734 |
| gross_profit_factor | 0.6655 |
| gross_win_rate | 0.4034 |
| sharpe_ratio | -13.2051 |
| sortino_ratio | -6.7558 |
| max_drawdown | 0.9918 |
| cagr | -0.9698 |
| net_avg_win | 14.1681 |
| net_avg_loss | -31.0850 |
| avg_hold_time_bars | 3.5179 |
| exposure | 0.2049 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

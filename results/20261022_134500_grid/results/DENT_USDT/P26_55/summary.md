# EMA Hourly Continuation — DENT/USDT P26_55

**Symbol:** DENT/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 712 |
| net_profit_factor | 0.3497 |
| net_win_rate | 0.3301 |
| gross_profit_factor | 0.6617 |
| gross_win_rate | 0.3371 |
| sharpe_ratio | -12.9449 |
| sortino_ratio | -6.5829 |
| max_drawdown | 0.9891 |
| cagr | -0.9623 |
| net_avg_win | 22.6213 |
| net_avg_loss | -31.8735 |
| avg_hold_time_bars | 3.7781 |
| exposure | 0.2242 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

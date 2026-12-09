# EMA Hourly Continuation — MAPO/USDT P12_34

**Symbol:** MAPO/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 630 |
| net_profit_factor | 0.1486 |
| net_win_rate | 0.2698 |
| gross_profit_factor | 0.7043 |
| gross_win_rate | 0.3302 |
| sharpe_ratio | -18.0163 |
| sortino_ratio | -9.3237 |
| max_drawdown | 0.9993 |
| cagr | -0.9950 |
| net_avg_win | 10.2589 |
| net_avg_loss | -25.5149 |
| avg_hold_time_bars | 5.5794 |
| exposure | 0.2929 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

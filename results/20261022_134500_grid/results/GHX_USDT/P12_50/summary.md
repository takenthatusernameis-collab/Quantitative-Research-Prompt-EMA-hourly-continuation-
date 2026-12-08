# EMA Hourly Continuation — GHX/USDT P12_50

**Symbol:** GHX/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 592 |
| net_profit_factor | 0.2988 |
| net_win_rate | 0.3632 |
| gross_profit_factor | 0.5561 |
| gross_win_rate | 0.3801 |
| sharpe_ratio | -11.1707 |
| sortino_ratio | -5.1832 |
| max_drawdown | 0.9728 |
| cagr | -0.9280 |
| net_avg_win | 19.2818 |
| net_avg_loss | -36.8000 |
| avg_hold_time_bars | 6.3902 |
| exposure | 0.3152 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

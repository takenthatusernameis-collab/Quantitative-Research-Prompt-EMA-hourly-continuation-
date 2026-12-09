# EMA Hourly Continuation — DAO/USDT P21_50

**Symbol:** DAO/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 765 |
| net_profit_factor | 0.1924 |
| net_win_rate | 0.2680 |
| gross_profit_factor | 0.3795 |
| gross_win_rate | 0.2850 |
| sharpe_ratio | -17.1696 |
| sortino_ratio | -9.2696 |
| max_drawdown | 0.9985 |
| cagr | -0.9913 |
| net_avg_win | 11.6005 |
| net_avg_loss | -22.0767 |
| avg_hold_time_bars | 4.4745 |
| exposure | 0.2853 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

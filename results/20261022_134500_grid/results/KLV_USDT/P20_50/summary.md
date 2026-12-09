# EMA Hourly Continuation — KLV/USDT P20_50

**Symbol:** KLV/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 500 |
| net_profit_factor | 0.2892 |
| net_win_rate | 0.3800 |
| gross_profit_factor | 0.6627 |
| gross_win_rate | 0.4020 |
| sharpe_ratio | -10.7818 |
| sortino_ratio | -4.6339 |
| max_drawdown | 0.9652 |
| cagr | -0.9133 |
| net_avg_win | 20.6619 |
| net_avg_loss | -43.7887 |
| avg_hold_time_bars | 6.6040 |
| exposure | 0.2752 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

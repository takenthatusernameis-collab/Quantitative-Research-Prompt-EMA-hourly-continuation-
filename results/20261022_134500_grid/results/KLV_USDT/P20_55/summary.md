# EMA Hourly Continuation — KLV/USDT P20_55

**Symbol:** KLV/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 488 |
| net_profit_factor | 0.2993 |
| net_win_rate | 0.3893 |
| gross_profit_factor | 0.6403 |
| gross_win_rate | 0.4016 |
| sharpe_ratio | -10.0271 |
| sortino_ratio | -4.2542 |
| max_drawdown | 0.9523 |
| cagr | -0.8907 |
| net_avg_win | 21.3964 |
| net_avg_loss | -45.5815 |
| avg_hold_time_bars | 7.1783 |
| exposure | 0.2919 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

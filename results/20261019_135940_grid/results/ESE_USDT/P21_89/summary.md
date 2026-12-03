# EMA Hourly Continuation — ESE/USDT P21_89

**Symbol:** ESE/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 643 |
| net_profit_factor | 0.5928 |
| net_win_rate | 0.4852 |
| gross_profit_factor | 0.8980 |
| gross_win_rate | 0.4883 |
| sharpe_ratio | -3.7726 |
| sortino_ratio | -1.3434 |
| max_drawdown | 0.8210 |
| cagr | -0.4779 |
| net_avg_win | 37.5437 |
| net_avg_loss | -59.6931 |
| avg_hold_time_bars | 14.9533 |
| exposure | 0.4370 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

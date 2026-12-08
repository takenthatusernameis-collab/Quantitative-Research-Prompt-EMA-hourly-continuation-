# EMA Hourly Continuation — C98/USDT P20_26

**Symbol:** C98/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 641 |
| net_profit_factor | 0.2875 |
| net_win_rate | 0.3682 |
| gross_profit_factor | 0.7658 |
| gross_win_rate | 0.4399 |
| sharpe_ratio | -13.1782 |
| sortino_ratio | -6.5092 |
| max_drawdown | 0.9906 |
| cagr | -0.9658 |
| net_avg_win | 16.9305 |
| net_avg_loss | -34.3148 |
| avg_hold_time_bars | 2.6911 |
| exposure | 0.1437 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

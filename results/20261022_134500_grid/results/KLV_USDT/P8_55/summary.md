# EMA Hourly Continuation — KLV/USDT P8_55

**Symbol:** KLV/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 459 |
| net_profit_factor | 0.3734 |
| net_win_rate | 0.4031 |
| gross_profit_factor | 0.7019 |
| gross_win_rate | 0.4205 |
| sharpe_ratio | -8.2852 |
| sortino_ratio | -3.3856 |
| max_drawdown | 0.9040 |
| cagr | -0.8176 |
| net_avg_win | 29.0772 |
| net_avg_loss | -52.5815 |
| avg_hold_time_bars | 14.7908 |
| exposure | 0.5657 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

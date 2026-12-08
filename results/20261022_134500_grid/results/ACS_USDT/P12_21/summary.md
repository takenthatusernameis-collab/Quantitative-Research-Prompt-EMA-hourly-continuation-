# EMA Hourly Continuation — ACS/USDT P12_21

**Symbol:** ACS/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 903 |
| net_profit_factor | 0.1486 |
| net_win_rate | 0.2791 |
| gross_profit_factor | 0.4935 |
| gross_win_rate | 0.3156 |
| sharpe_ratio | -19.8004 |
| sortino_ratio | -11.6697 |
| max_drawdown | 0.9998 |
| cagr | -0.9980 |
| net_avg_win | 6.9242 |
| net_avg_loss | -18.0384 |
| avg_hold_time_bars | 3.3355 |
| exposure | 0.2489 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

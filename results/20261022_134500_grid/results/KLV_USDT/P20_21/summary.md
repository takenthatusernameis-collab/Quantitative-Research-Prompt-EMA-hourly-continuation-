# EMA Hourly Continuation — KLV/USDT P20_21

**Symbol:** KLV/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 637 |
| net_profit_factor | 0.0850 |
| net_win_rate | 0.2119 |
| gross_profit_factor | 0.4214 |
| gross_win_rate | 0.2998 |
| sharpe_ratio | -20.7451 |
| sortino_ratio | -11.6054 |
| max_drawdown | 0.9999 |
| cagr | -0.9986 |
| net_avg_win | 6.8846 |
| net_avg_loss | -21.7692 |
| avg_hold_time_bars | 2.2449 |
| exposure | 0.1192 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

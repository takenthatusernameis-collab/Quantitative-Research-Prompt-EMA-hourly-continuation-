# EMA Hourly Continuation — MBL/USDT P20_26

**Symbol:** MBL/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 710 |
| net_profit_factor | 0.0588 |
| net_win_rate | 0.2521 |
| gross_profit_factor | 0.3352 |
| gross_win_rate | 0.3056 |
| sharpe_ratio | -19.4564 |
| sortino_ratio | -10.5990 |
| max_drawdown | 0.9997 |
| cagr | -0.9969 |
| net_avg_win | 3.4903 |
| net_avg_loss | -20.0024 |
| avg_hold_time_bars | 3.8944 |
| exposure | 0.2285 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

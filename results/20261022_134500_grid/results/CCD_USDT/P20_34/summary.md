# EMA Hourly Continuation — CCD/USDT P20_34

**Symbol:** CCD/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 880 |
| net_profit_factor | 0.1419 |
| net_win_rate | 0.3523 |
| gross_profit_factor | 0.8525 |
| gross_win_rate | 0.4159 |
| sharpe_ratio | -11.9144 |
| sortino_ratio | -5.0470 |
| max_drawdown | 0.9992 |
| cagr | -0.9405 |
| net_avg_win | 5.3289 |
| net_avg_loss | -20.4279 |
| avg_hold_time_bars | 4.0432 |
| exposure | 0.1610 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

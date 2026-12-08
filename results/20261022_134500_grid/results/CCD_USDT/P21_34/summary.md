# EMA Hourly Continuation — CCD/USDT P21_34

**Symbol:** CCD/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 861 |
| net_profit_factor | 0.1419 |
| net_win_rate | 0.3542 |
| gross_profit_factor | 0.8956 |
| gross_win_rate | 0.4193 |
| sharpe_ratio | -11.8966 |
| sortino_ratio | -4.9992 |
| max_drawdown | 0.9992 |
| cagr | -0.9393 |
| net_avg_win | 5.4184 |
| net_avg_loss | -20.9426 |
| avg_hold_time_bars | 3.8537 |
| exposure | 0.1501 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — GAS/USDT P26_55

**Symbol:** GAS/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 471 |
| net_profit_factor | 0.3300 |
| net_win_rate | 0.3800 |
| gross_profit_factor | 0.7384 |
| gross_win_rate | 0.4183 |
| sharpe_ratio | -9.9019 |
| sortino_ratio | -4.1732 |
| max_drawdown | 0.9438 |
| cagr | -0.8734 |
| net_avg_win | 25.8987 |
| net_avg_loss | -48.1031 |
| avg_hold_time_bars | 5.5032 |
| exposure | 0.2160 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

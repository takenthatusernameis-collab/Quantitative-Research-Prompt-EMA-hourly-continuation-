# EMA Hourly Continuation — SPX/USDT P12_34

**Symbol:** SPX/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 731 |
| net_profit_factor | 0.6081 |
| net_win_rate | 0.4514 |
| gross_profit_factor | 0.9714 |
| gross_win_rate | 0.4637 |
| sharpe_ratio | -7.4688 |
| sortino_ratio | -3.8285 |
| max_drawdown | 0.9263 |
| cagr | -0.8437 |
| net_avg_win | 43.4061 |
| net_avg_loss | -58.7370 |
| avg_hold_time_bars | 4.0629 |
| exposure | 0.2455 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

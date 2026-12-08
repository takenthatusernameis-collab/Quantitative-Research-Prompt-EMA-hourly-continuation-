# EMA Hourly Continuation — LYX/USDT P34_50

**Symbol:** LYX/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 565 |
| net_profit_factor | 0.2781 |
| net_win_rate | 0.3186 |
| gross_profit_factor | 0.5260 |
| gross_win_rate | 0.3363 |
| sharpe_ratio | -12.5398 |
| sortino_ratio | -5.7762 |
| max_drawdown | 0.9807 |
| cagr | -0.9433 |
| net_avg_win | 20.9770 |
| net_avg_loss | -35.2717 |
| avg_hold_time_bars | 3.3858 |
| exposure | 0.1594 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

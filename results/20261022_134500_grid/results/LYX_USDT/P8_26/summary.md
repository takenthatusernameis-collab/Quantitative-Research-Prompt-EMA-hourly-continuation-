# EMA Hourly Continuation — LYX/USDT P8_26

**Symbol:** LYX/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 995 |
| net_profit_factor | 0.3068 |
| net_win_rate | 0.3417 |
| gross_profit_factor | 0.5501 |
| gross_win_rate | 0.3508 |
| sharpe_ratio | -15.2467 |
| sortino_ratio | -9.1143 |
| max_drawdown | 0.9984 |
| cagr | -0.9905 |
| net_avg_win | 12.9966 |
| net_avg_loss | -21.9876 |
| avg_hold_time_bars | 3.4402 |
| exposure | 0.2853 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

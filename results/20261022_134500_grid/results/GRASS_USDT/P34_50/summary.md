# EMA Hourly Continuation — GRASS/USDT P34_50

**Symbol:** GRASS/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 556 |
| net_profit_factor | 0.4401 |
| net_win_rate | 0.4586 |
| gross_profit_factor | 0.9245 |
| gross_win_rate | 0.4820 |
| sharpe_ratio | -7.3062 |
| sortino_ratio | -3.2883 |
| max_drawdown | 0.8911 |
| cagr | -0.8005 |
| net_avg_win | 27.4331 |
| net_avg_loss | -52.8117 |
| avg_hold_time_bars | 2.4766 |
| exposure | 0.1148 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

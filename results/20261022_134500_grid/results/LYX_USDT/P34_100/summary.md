# EMA Hourly Continuation — LYX/USDT P34_100

**Symbol:** LYX/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 439 |
| net_profit_factor | 0.5285 |
| net_win_rate | 0.4214 |
| gross_profit_factor | 0.7301 |
| gross_win_rate | 0.4237 |
| sharpe_ratio | -5.5868 |
| sortino_ratio | -2.2407 |
| max_drawdown | 0.7604 |
| cagr | -0.6477 |
| net_avg_win | 46.0766 |
| net_avg_loss | -63.4980 |
| avg_hold_time_bars | 7.6059 |
| exposure | 0.2782 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

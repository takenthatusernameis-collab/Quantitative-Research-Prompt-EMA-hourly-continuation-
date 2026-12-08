# EMA Hourly Continuation — LRC/USDT P21_26

**Symbol:** LRC/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 799 |
| net_profit_factor | 0.2044 |
| net_win_rate | 0.2916 |
| gross_profit_factor | 0.7152 |
| gross_win_rate | 0.3642 |
| sharpe_ratio | -18.3492 |
| sortino_ratio | -10.2995 |
| max_drawdown | 0.9995 |
| cagr | -0.9960 |
| net_avg_win | 11.0175 |
| net_avg_loss | -22.1942 |
| avg_hold_time_bars | 2.0964 |
| exposure | 0.1396 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

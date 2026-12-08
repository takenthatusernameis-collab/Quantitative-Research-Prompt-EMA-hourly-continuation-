# EMA Hourly Continuation — GRASS/USDT P12_55

**Symbol:** GRASS/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 539 |
| net_profit_factor | 0.6396 |
| net_win_rate | 0.4842 |
| gross_profit_factor | 0.9742 |
| gross_win_rate | 0.4935 |
| sharpe_ratio | -4.2816 |
| sortino_ratio | -1.9033 |
| max_drawdown | 0.7267 |
| cagr | -0.5928 |
| net_avg_win | 48.1410 |
| net_avg_loss | -70.6619 |
| avg_hold_time_bars | 9.2134 |
| exposure | 0.4138 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

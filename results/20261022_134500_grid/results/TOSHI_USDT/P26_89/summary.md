# EMA Hourly Continuation — TOSHI/USDT P26_89

**Symbol:** TOSHI/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 400 |
| net_profit_factor | 0.6235 |
| net_win_rate | 0.4725 |
| gross_profit_factor | 0.9951 |
| gross_win_rate | 0.4950 |
| sharpe_ratio | -4.4645 |
| sortino_ratio | -1.6902 |
| max_drawdown | 0.6971 |
| cagr | -0.5602 |
| net_avg_win | 59.4323 |
| net_avg_loss | -85.3869 |
| avg_hold_time_bars | 9.5775 |
| exposure | 0.3166 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

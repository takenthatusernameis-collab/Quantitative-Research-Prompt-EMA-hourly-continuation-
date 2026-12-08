# EMA Hourly Continuation — POND/USDT P26_55

**Symbol:** POND/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 568 |
| net_profit_factor | 0.3244 |
| net_win_rate | 0.3574 |
| gross_profit_factor | 0.6527 |
| gross_win_rate | 0.3732 |
| sharpe_ratio | -10.7443 |
| sortino_ratio | -4.9049 |
| max_drawdown | 0.9645 |
| cagr | -0.9110 |
| net_avg_win | 22.7879 |
| net_avg_loss | -39.0745 |
| avg_hold_time_bars | 4.7183 |
| exposure | 0.2233 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

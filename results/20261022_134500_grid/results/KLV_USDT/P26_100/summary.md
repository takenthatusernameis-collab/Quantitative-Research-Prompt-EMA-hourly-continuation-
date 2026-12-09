# EMA Hourly Continuation — KLV/USDT P26_100

**Symbol:** KLV/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 281 |
| net_profit_factor | 0.4832 |
| net_win_rate | 0.4484 |
| gross_profit_factor | 0.8167 |
| gross_win_rate | 0.4591 |
| sharpe_ratio | -4.5832 |
| sortino_ratio | -1.4602 |
| max_drawdown | 0.6487 |
| cagr | -0.5065 |
| net_avg_win | 46.0052 |
| net_avg_loss | -77.3955 |
| avg_hold_time_bars | 18.6121 |
| exposure | 0.4358 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

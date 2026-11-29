# EMA Hourly Continuation — HEART/USDT P20_55

**Symbol:** HEART/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 732 |
| net_profit_factor | 0.4600 |
| net_win_rate | 0.4126 |
| gross_profit_factor | 0.7181 |
| gross_win_rate | 0.4194 |
| sharpe_ratio | -6.9004 |
| sortino_ratio | -2.6142 |
| max_drawdown | 0.9645 |
| cagr | -0.7303 |
| net_avg_win | 27.1553 |
| net_avg_loss | -41.4619 |
| avg_hold_time_bars | 7.3743 |
| exposure | 0.2454 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — STORJ/USDT P50_89

**Symbol:** STORJ/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 435 |
| net_profit_factor | 0.3552 |
| net_win_rate | 0.3908 |
| gross_profit_factor | 0.7595 |
| gross_win_rate | 0.4000 |
| sharpe_ratio | -8.8755 |
| sortino_ratio | -3.5735 |
| max_drawdown | 0.9093 |
| cagr | -0.8254 |
| net_avg_win | 29.4332 |
| net_avg_loss | -53.1619 |
| avg_hold_time_bars | 4.7011 |
| exposure | 0.1704 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — POND/USDT P8_100

**Symbol:** POND/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 423 |
| net_profit_factor | 0.4774 |
| net_win_rate | 0.3735 |
| gross_profit_factor | 0.6884 |
| gross_win_rate | 0.3783 |
| sharpe_ratio | -7.1586 |
| sortino_ratio | -2.7980 |
| max_drawdown | 0.8480 |
| cagr | -0.7356 |
| net_avg_win | 48.4655 |
| net_avg_loss | -60.5328 |
| avg_hold_time_bars | 18.6076 |
| exposure | 0.6559 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

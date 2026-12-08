# EMA Hourly Continuation — SUPRA/USDT P12_55

**Symbol:** SUPRA/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 760 |
| net_profit_factor | 0.6391 |
| net_win_rate | 0.4474 |
| gross_profit_factor | 0.9388 |
| gross_win_rate | 0.4553 |
| sharpe_ratio | -6.7753 |
| sortino_ratio | -3.5373 |
| max_drawdown | 0.9115 |
| cagr | -0.8190 |
| net_avg_win | 47.0817 |
| net_avg_loss | -59.6335 |
| avg_hold_time_bars | 4.7961 |
| exposure | 0.3038 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — FORT/USDT P26_200

**Symbol:** FORT/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 308 |
| net_profit_factor | 0.5224 |
| net_win_rate | 0.4188 |
| gross_profit_factor | 0.7478 |
| gross_win_rate | 0.4188 |
| sharpe_ratio | -4.8613 |
| sortino_ratio | -1.6165 |
| max_drawdown | 0.6606 |
| cagr | -0.5349 |
| net_avg_win | 55.3208 |
| net_avg_loss | -76.3190 |
| avg_hold_time_bars | 17.6981 |
| exposure | 0.4506 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

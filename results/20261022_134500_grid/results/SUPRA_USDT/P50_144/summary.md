# EMA Hourly Continuation — SUPRA/USDT P50_144

**Symbol:** SUPRA/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 391 |
| net_profit_factor | 0.5222 |
| net_win_rate | 0.4143 |
| gross_profit_factor | 0.7678 |
| gross_win_rate | 0.4194 |
| sharpe_ratio | -5.8015 |
| sortino_ratio | -2.1616 |
| max_drawdown | 0.7727 |
| cagr | -0.6546 |
| net_avg_win | 51.7383 |
| net_avg_loss | -70.0885 |
| avg_hold_time_bars | 7.3274 |
| exposure | 0.2387 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

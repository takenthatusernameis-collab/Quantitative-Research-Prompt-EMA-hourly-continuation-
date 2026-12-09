# EMA Hourly Continuation — SCR/USDT P50_144

**Symbol:** SCR/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 281 |
| net_profit_factor | 0.6176 |
| net_win_rate | 0.4875 |
| gross_profit_factor | 0.9443 |
| gross_win_rate | 0.4875 |
| sharpe_ratio | -3.3704 |
| sortino_ratio | -1.0709 |
| max_drawdown | 0.5231 |
| cagr | -0.4069 |
| net_avg_win | 60.2363 |
| net_avg_loss | -92.7962 |
| avg_hold_time_bars | 12.4662 |
| exposure | 0.2919 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

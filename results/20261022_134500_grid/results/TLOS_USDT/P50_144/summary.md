# EMA Hourly Continuation — TLOS/USDT P50_144

**Symbol:** TLOS/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 182 |
| net_profit_factor | 0.4886 |
| net_win_rate | 0.4560 |
| gross_profit_factor | 0.9297 |
| gross_win_rate | 0.4780 |
| sharpe_ratio | -4.0812 |
| sortino_ratio | -1.0390 |
| max_drawdown | 0.5420 |
| cagr | -0.4122 |
| net_avg_win | 59.5186 |
| net_avg_loss | -102.1302 |
| avg_hold_time_bars | 18.5165 |
| exposure | 0.2808 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — ALICE/USDT P50_144

**Symbol:** ALICE/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 312 |
| net_profit_factor | 0.5685 |
| net_win_rate | 0.4551 |
| gross_profit_factor | 0.8749 |
| gross_win_rate | 0.4679 |
| sharpe_ratio | -4.1343 |
| sortino_ratio | -1.3960 |
| max_drawdown | 0.5968 |
| cagr | -0.4810 |
| net_avg_win | 54.9947 |
| net_avg_loss | -80.8036 |
| avg_hold_time_bars | 10.8654 |
| exposure | 0.2825 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

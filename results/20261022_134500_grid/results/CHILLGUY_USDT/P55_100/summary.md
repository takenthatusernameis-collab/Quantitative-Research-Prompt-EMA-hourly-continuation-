# EMA Hourly Continuation — CHILLGUY/USDT P55_100

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 370 |
| net_profit_factor | 0.5789 |
| net_win_rate | 0.4649 |
| gross_profit_factor | 0.8815 |
| gross_win_rate | 0.4703 |
| sharpe_ratio | -4.3826 |
| sortino_ratio | -1.6124 |
| max_drawdown | 0.6533 |
| cagr | -0.5334 |
| net_avg_win | 51.7948 |
| net_avg_loss | -77.7211 |
| avg_hold_time_bars | 5.7622 |
| exposure | 0.1777 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

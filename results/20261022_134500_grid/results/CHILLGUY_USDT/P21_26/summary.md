# EMA Hourly Continuation — CHILLGUY/USDT P21_26

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 634 |
| net_profit_factor | 0.3213 |
| net_win_rate | 0.4022 |
| gross_profit_factor | 0.7472 |
| gross_win_rate | 0.4353 |
| sharpe_ratio | -11.5889 |
| sortino_ratio | -5.6302 |
| max_drawdown | 0.9812 |
| cagr | -0.9442 |
| net_avg_win | 18.2119 |
| net_avg_loss | -38.1320 |
| avg_hold_time_bars | 2.2650 |
| exposure | 0.1197 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — KAIA/USDT P12_50

**Symbol:** KAIA/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 549 |
| net_profit_factor | 0.4247 |
| net_win_rate | 0.4353 |
| gross_profit_factor | 0.8904 |
| gross_win_rate | 0.4645 |
| sharpe_ratio | -8.1095 |
| sortino_ratio | -3.6192 |
| max_drawdown | 0.9164 |
| cagr | -0.8328 |
| net_avg_win | 28.2758 |
| net_avg_loss | -51.3290 |
| avg_hold_time_bars | 8.5574 |
| exposure | 0.3883 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

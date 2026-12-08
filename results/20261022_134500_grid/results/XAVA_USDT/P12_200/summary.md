# EMA Hourly Continuation — XAVA/USDT P12_200

**Symbol:** XAVA/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 145 |
| net_profit_factor | 0.6022 |
| net_win_rate | 0.4897 |
| gross_profit_factor | 0.9205 |
| gross_win_rate | 0.4897 |
| sharpe_ratio | -2.2991 |
| sortino_ratio | -0.5189 |
| max_drawdown | 0.3676 |
| cagr | -0.2276 |
| net_avg_win | 63.5409 |
| net_avg_loss | -101.2309 |
| avg_hold_time_bars | 64.7448 |
| exposure | 0.7823 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

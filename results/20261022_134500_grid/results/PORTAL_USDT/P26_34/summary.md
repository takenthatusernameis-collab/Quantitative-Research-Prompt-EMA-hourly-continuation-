# EMA Hourly Continuation — PORTAL/USDT P26_34

**Symbol:** PORTAL/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 630 |
| net_profit_factor | 0.3234 |
| net_win_rate | 0.4222 |
| gross_profit_factor | 0.7939 |
| gross_win_rate | 0.4651 |
| sharpe_ratio | -10.4205 |
| sortino_ratio | -5.0445 |
| max_drawdown | 0.9702 |
| cagr | -0.9220 |
| net_avg_win | 17.4247 |
| net_avg_loss | -39.3711 |
| avg_hold_time_bars | 2.4317 |
| exposure | 0.1277 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

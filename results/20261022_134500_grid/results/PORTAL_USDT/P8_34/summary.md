# EMA Hourly Continuation — PORTAL/USDT P8_34

**Symbol:** PORTAL/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 748 |
| net_profit_factor | 0.4212 |
| net_win_rate | 0.4198 |
| gross_profit_factor | 0.7330 |
| gross_win_rate | 0.4318 |
| sharpe_ratio | -9.2982 |
| sortino_ratio | -4.8383 |
| max_drawdown | 0.9615 |
| cagr | -0.9059 |
| net_avg_win | 22.2614 |
| net_avg_loss | -38.2429 |
| avg_hold_time_bars | 5.8035 |
| exposure | 0.3618 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

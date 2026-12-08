# EMA Hourly Continuation — POND/USDT P8_12

**Symbol:** POND/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1015 |
| net_profit_factor | 0.2416 |
| net_win_rate | 0.2887 |
| gross_profit_factor | 0.9127 |
| gross_win_rate | 0.3350 |
| sharpe_ratio | -20.0689 |
| sortino_ratio | -12.5107 |
| max_drawdown | 0.9999 |
| cagr | -0.9985 |
| net_avg_win | 10.8687 |
| net_avg_loss | -18.2592 |
| avg_hold_time_bars | 2.4256 |
| exposure | 0.2052 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

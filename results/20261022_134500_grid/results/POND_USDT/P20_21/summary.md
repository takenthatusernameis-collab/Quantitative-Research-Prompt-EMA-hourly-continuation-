# EMA Hourly Continuation — POND/USDT P20_21

**Symbol:** POND/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 727 |
| net_profit_factor | 0.1572 |
| net_win_rate | 0.2682 |
| gross_profit_factor | 0.7275 |
| gross_win_rate | 0.3370 |
| sharpe_ratio | -18.6438 |
| sortino_ratio | -10.1293 |
| max_drawdown | 0.9995 |
| cagr | -0.9961 |
| net_avg_win | 9.5607 |
| net_avg_loss | -22.2919 |
| avg_hold_time_bars | 2.2916 |
| exposure | 0.1388 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

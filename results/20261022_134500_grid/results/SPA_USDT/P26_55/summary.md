# EMA Hourly Continuation — SPA/USDT P26_55

**Symbol:** SPA/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 470 |
| net_profit_factor | 0.2931 |
| net_win_rate | 0.3723 |
| gross_profit_factor | 0.6664 |
| gross_win_rate | 0.4021 |
| sharpe_ratio | -9.8324 |
| sortino_ratio | -4.1189 |
| max_drawdown | 0.9390 |
| cagr | -0.8684 |
| net_avg_win | 22.2176 |
| net_avg_loss | -44.9711 |
| avg_hold_time_bars | 6.0468 |
| exposure | 0.2368 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

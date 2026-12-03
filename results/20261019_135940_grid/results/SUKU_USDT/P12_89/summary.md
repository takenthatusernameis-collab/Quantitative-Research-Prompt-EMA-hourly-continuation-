# EMA Hourly Continuation — SUKU/USDT P12_89

**Symbol:** SUKU/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 726 |
| net_profit_factor | 0.6745 |
| net_win_rate | 0.4642 |
| gross_profit_factor | 1.0487 |
| gross_win_rate | 0.4780 |
| sharpe_ratio | -4.3035 |
| sortino_ratio | -1.6299 |
| max_drawdown | 0.8609 |
| cagr | -0.5409 |
| net_avg_win | 52.7858 |
| net_avg_loss | -67.7981 |
| avg_hold_time_bars | 14.2755 |
| exposure | 0.4711 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

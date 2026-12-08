# EMA Hourly Continuation — GIGA/USDT P20_50

**Symbol:** GIGA/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 537 |
| net_profit_factor | 0.5642 |
| net_win_rate | 0.4264 |
| gross_profit_factor | 0.8551 |
| gross_win_rate | 0.4376 |
| sharpe_ratio | -6.7826 |
| sortino_ratio | -3.0014 |
| max_drawdown | 0.8690 |
| cagr | -0.7586 |
| net_avg_win | 48.5872 |
| net_avg_loss | -64.0332 |
| avg_hold_time_bars | 5.5307 |
| exposure | 0.2455 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

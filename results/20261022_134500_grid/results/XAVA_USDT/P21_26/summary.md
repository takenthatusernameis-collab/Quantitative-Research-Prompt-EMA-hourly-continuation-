# EMA Hourly Continuation — XAVA/USDT P21_26

**Symbol:** XAVA/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 559 |
| net_profit_factor | 0.0697 |
| net_win_rate | 0.1843 |
| gross_profit_factor | 0.4920 |
| gross_win_rate | 0.2755 |
| sharpe_ratio | -20.2958 |
| sortino_ratio | -10.6495 |
| max_drawdown | 0.9998 |
| cagr | -0.9978 |
| net_avg_win | 7.2687 |
| net_avg_loss | -23.5667 |
| avg_hold_time_bars | 3.5492 |
| exposure | 0.1653 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

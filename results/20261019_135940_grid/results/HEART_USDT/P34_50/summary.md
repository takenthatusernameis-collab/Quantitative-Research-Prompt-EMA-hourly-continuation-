# EMA Hourly Continuation — HEART/USDT P34_50

**Symbol:** HEART/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 661 |
| net_profit_factor | 0.3239 |
| net_win_rate | 0.3495 |
| gross_profit_factor | 0.6227 |
| gross_win_rate | 0.3722 |
| sharpe_ratio | -9.4727 |
| sortino_ratio | -3.4730 |
| max_drawdown | 0.9889 |
| cagr | -0.8332 |
| net_avg_win | 20.5088 |
| net_avg_loss | -34.0146 |
| avg_hold_time_bars | 3.5356 |
| exposure | 0.1062 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

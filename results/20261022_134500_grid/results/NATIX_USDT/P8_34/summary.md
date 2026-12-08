# EMA Hourly Continuation — NATIX/USDT P8_34

**Symbol:** NATIX/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 727 |
| net_profit_factor | 0.3222 |
| net_win_rate | 0.3604 |
| gross_profit_factor | 0.7130 |
| gross_win_rate | 0.3741 |
| sharpe_ratio | -11.8230 |
| sortino_ratio | -6.0756 |
| max_drawdown | 0.9846 |
| cagr | -0.9520 |
| net_avg_win | 17.8610 |
| net_avg_loss | -31.2335 |
| avg_hold_time_bars | 5.8900 |
| exposure | 0.3568 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

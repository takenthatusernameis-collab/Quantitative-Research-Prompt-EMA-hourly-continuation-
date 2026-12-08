# EMA Hourly Continuation — NATIX/USDT P50_144

**Symbol:** NATIX/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 111 |
| net_profit_factor | 0.6251 |
| net_win_rate | 0.4865 |
| gross_profit_factor | 0.9440 |
| gross_win_rate | 0.4865 |
| sharpe_ratio | -1.9659 |
| sortino_ratio | -0.3874 |
| max_drawdown | 0.2563 |
| cagr | -0.1751 |
| net_avg_win | 71.5824 |
| net_avg_loss | -108.4781 |
| avg_hold_time_bars | 62.3604 |
| exposure | 0.5768 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

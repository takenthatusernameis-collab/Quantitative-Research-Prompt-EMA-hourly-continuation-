# EMA Hourly Continuation — STORJ/USDT P12_20

**Symbol:** STORJ/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 839 |
| net_profit_factor | 0.2487 |
| net_win_rate | 0.3242 |
| gross_profit_factor | 0.7747 |
| gross_win_rate | 0.3874 |
| sharpe_ratio | -16.6824 |
| sortino_ratio | -9.4681 |
| max_drawdown | 0.9987 |
| cagr | -0.9924 |
| net_avg_win | 12.1573 |
| net_avg_loss | -23.4466 |
| avg_hold_time_bars | 2.7795 |
| exposure | 0.1943 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

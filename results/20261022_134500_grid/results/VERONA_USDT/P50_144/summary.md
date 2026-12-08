# EMA Hourly Continuation — VERONA/USDT P50_144

**Symbol:** VERONA/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 227 |
| net_profit_factor | 0.4714 |
| net_win_rate | 0.3965 |
| gross_profit_factor | 0.7021 |
| gross_win_rate | 0.4097 |
| sharpe_ratio | -4.6046 |
| sortino_ratio | -1.3207 |
| max_drawdown | 0.5824 |
| cagr | -0.4640 |
| net_avg_win | 56.9214 |
| net_avg_loss | -79.3175 |
| avg_hold_time_bars | 14.0661 |
| exposure | 0.2661 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

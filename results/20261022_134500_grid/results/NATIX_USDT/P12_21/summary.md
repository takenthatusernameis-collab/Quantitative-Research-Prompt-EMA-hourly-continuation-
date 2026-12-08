# EMA Hourly Continuation — NATIX/USDT P12_21

**Symbol:** NATIX/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 741 |
| net_profit_factor | 0.1318 |
| net_win_rate | 0.2821 |
| gross_profit_factor | 0.5152 |
| gross_win_rate | 0.3171 |
| sharpe_ratio | -17.3122 |
| sortino_ratio | -9.2642 |
| max_drawdown | 0.9989 |
| cagr | -0.9931 |
| net_avg_win | 7.2568 |
| net_avg_loss | -21.6273 |
| avg_hold_time_bars | 3.0958 |
| exposure | 0.1912 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

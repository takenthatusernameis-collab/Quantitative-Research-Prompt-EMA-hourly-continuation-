# EMA Hourly Continuation — AVAIL/USDT P100_200

**Symbol:** AVAIL/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 188 |
| net_profit_factor | 0.3821 |
| net_win_rate | 0.4043 |
| gross_profit_factor | 0.6083 |
| gross_win_rate | 0.4043 |
| sharpe_ratio | -4.8013 |
| sortino_ratio | -1.2502 |
| max_drawdown | 0.6043 |
| cagr | -0.4586 |
| net_avg_win | 46.2595 |
| net_avg_loss | -82.1505 |
| avg_hold_time_bars | 13.4521 |
| exposure | 0.2107 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

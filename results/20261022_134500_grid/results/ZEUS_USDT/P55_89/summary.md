# EMA Hourly Continuation — ZEUS/USDT P55_89

**Symbol:** ZEUS/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 548 |
| net_profit_factor | 0.4443 |
| net_win_rate | 0.3339 |
| gross_profit_factor | 0.7107 |
| gross_win_rate | 0.3431 |
| sharpe_ratio | -10.8519 |
| sortino_ratio | -4.8369 |
| max_drawdown | 0.9666 |
| cagr | -0.9099 |
| net_avg_win | 42.0665 |
| net_avg_loss | -47.4739 |
| avg_hold_time_bars | 3.0912 |
| exposure | 0.1412 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

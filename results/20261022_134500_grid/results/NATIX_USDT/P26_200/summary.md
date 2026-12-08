# EMA Hourly Continuation — NATIX/USDT P26_200

**Symbol:** NATIX/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 86 |
| net_profit_factor | 0.9020 |
| net_win_rate | 0.5233 |
| gross_profit_factor | 1.0853 |
| gross_win_rate | 0.5233 |
| sharpe_ratio | -0.3582 |
| sortino_ratio | -0.0645 |
| max_drawdown | 0.1220 |
| cagr | -0.0313 |
| net_avg_win | 87.2347 |
| net_avg_loss | -106.1496 |
| avg_hold_time_bars | 99.6860 |
| exposure | 0.7144 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

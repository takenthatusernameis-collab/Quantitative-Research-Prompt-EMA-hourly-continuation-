# EMA Hourly Continuation — GIGA/USDT P21_34

**Symbol:** GIGA/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 608 |
| net_profit_factor | 0.4289 |
| net_win_rate | 0.3766 |
| gross_profit_factor | 0.7539 |
| gross_win_rate | 0.3997 |
| sharpe_ratio | -10.2124 |
| sortino_ratio | -4.8422 |
| max_drawdown | 0.9624 |
| cagr | -0.9039 |
| net_avg_win | 31.5089 |
| net_avg_loss | -44.3843 |
| avg_hold_time_bars | 3.4457 |
| exposure | 0.1732 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

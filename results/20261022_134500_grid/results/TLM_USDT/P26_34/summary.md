# EMA Hourly Continuation — TLM/USDT P26_34

**Symbol:** TLM/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 583 |
| net_profit_factor | 0.2709 |
| net_win_rate | 0.3465 |
| gross_profit_factor | 0.7257 |
| gross_win_rate | 0.4134 |
| sharpe_ratio | -12.6271 |
| sortino_ratio | -5.9335 |
| max_drawdown | 0.9848 |
| cagr | -0.9499 |
| net_avg_win | 18.0979 |
| net_avg_loss | -35.4219 |
| avg_hold_time_bars | 2.5695 |
| exposure | 0.1238 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

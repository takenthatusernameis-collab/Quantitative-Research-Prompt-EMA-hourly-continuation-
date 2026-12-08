# EMA Hourly Continuation — TLM/USDT P26_89

**Symbol:** TLM/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 423 |
| net_profit_factor | 0.4945 |
| net_win_rate | 0.4279 |
| gross_profit_factor | 0.8198 |
| gross_win_rate | 0.4468 |
| sharpe_ratio | -6.4221 |
| sortino_ratio | -2.5071 |
| max_drawdown | 0.8155 |
| cagr | -0.7021 |
| net_avg_win | 43.8975 |
| net_avg_loss | -66.3961 |
| avg_hold_time_bars | 8.5248 |
| exposure | 0.2980 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

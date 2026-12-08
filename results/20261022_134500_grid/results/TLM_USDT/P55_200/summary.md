# EMA Hourly Continuation — TLM/USDT P55_200

**Symbol:** TLM/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 287 |
| net_profit_factor | 0.5059 |
| net_win_rate | 0.4216 |
| gross_profit_factor | 0.7869 |
| gross_win_rate | 0.4355 |
| sharpe_ratio | -4.7967 |
| sortino_ratio | -1.5371 |
| max_drawdown | 0.6474 |
| cagr | -0.5204 |
| net_avg_win | 53.9384 |
| net_avg_loss | -77.7224 |
| avg_hold_time_bars | 13.1185 |
| exposure | 0.3112 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

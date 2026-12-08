# EMA Hourly Continuation — GOAT/USDT P34_89

**Symbol:** GOAT/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 383 |
| net_profit_factor | 0.5233 |
| net_win_rate | 0.4491 |
| gross_profit_factor | 0.8241 |
| gross_win_rate | 0.4595 |
| sharpe_ratio | -5.1686 |
| sortino_ratio | -1.9333 |
| max_drawdown | 0.7205 |
| cagr | -0.5974 |
| net_avg_win | 45.6597 |
| net_avg_loss | -71.1245 |
| avg_hold_time_bars | 9.2402 |
| exposure | 0.2925 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

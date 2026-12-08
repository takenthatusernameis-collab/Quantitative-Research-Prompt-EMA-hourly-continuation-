# EMA Hourly Continuation — COOKIE/USDT P34_200

**Symbol:** COOKIE/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 242 |
| net_profit_factor | 0.5230 |
| net_win_rate | 0.4091 |
| gross_profit_factor | 0.7620 |
| gross_win_rate | 0.4215 |
| sharpe_ratio | -4.4893 |
| sortino_ratio | -1.3325 |
| max_drawdown | 0.5836 |
| cagr | -0.4682 |
| net_avg_win | 64.1255 |
| net_avg_loss | -84.8776 |
| avg_hold_time_bars | 21.8636 |
| exposure | 0.4409 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

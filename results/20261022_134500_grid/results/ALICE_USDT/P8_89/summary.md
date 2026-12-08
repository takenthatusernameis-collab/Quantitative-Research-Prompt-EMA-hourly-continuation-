# EMA Hourly Continuation — ALICE/USDT P8_89

**Symbol:** ALICE/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 502 |
| net_profit_factor | 0.5439 |
| net_win_rate | 0.4442 |
| gross_profit_factor | 0.8012 |
| gross_win_rate | 0.4542 |
| sharpe_ratio | -5.7029 |
| sortino_ratio | -2.4233 |
| max_drawdown | 0.8036 |
| cagr | -0.6894 |
| net_avg_win | 42.7024 |
| net_avg_loss | -62.7474 |
| avg_hold_time_bars | 13.6833 |
| exposure | 0.5724 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

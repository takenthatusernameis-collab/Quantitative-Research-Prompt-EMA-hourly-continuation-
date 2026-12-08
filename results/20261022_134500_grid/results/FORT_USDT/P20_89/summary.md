# EMA Hourly Continuation — FORT/USDT P20_89

**Symbol:** FORT/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 429 |
| net_profit_factor | 0.4858 |
| net_win_rate | 0.4126 |
| gross_profit_factor | 0.7776 |
| gross_win_rate | 0.4266 |
| sharpe_ratio | -6.2190 |
| sortino_ratio | -2.4500 |
| max_drawdown | 0.7962 |
| cagr | -0.6837 |
| net_avg_win | 42.4828 |
| net_avg_loss | -61.4248 |
| avg_hold_time_bars | 9.9557 |
| exposure | 0.3531 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

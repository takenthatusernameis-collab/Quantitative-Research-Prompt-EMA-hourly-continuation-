# EMA Hourly Continuation — LMWR/USDT P55_89

**Symbol:** LMWR/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 450 |
| net_profit_factor | 0.3658 |
| net_win_rate | 0.4111 |
| gross_profit_factor | 0.7657 |
| gross_win_rate | 0.4422 |
| sharpe_ratio | -8.2301 |
| sortino_ratio | -3.3704 |
| max_drawdown | 0.8962 |
| cagr | -0.8023 |
| net_avg_win | 27.7948 |
| net_avg_loss | -53.0428 |
| avg_hold_time_bars | 4.5289 |
| exposure | 0.1698 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

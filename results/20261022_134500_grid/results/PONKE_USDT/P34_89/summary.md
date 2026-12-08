# EMA Hourly Continuation — PONKE/USDT P34_89

**Symbol:** PONKE/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 477 |
| net_profit_factor | 0.5253 |
| net_win_rate | 0.4193 |
| gross_profit_factor | 0.8671 |
| gross_win_rate | 0.4256 |
| sharpe_ratio | -7.0872 |
| sortino_ratio | -2.9328 |
| max_drawdown | 0.8611 |
| cagr | -0.7592 |
| net_avg_win | 47.5767 |
| net_avg_loss | -65.3999 |
| avg_hold_time_bars | 5.4633 |
| exposure | 0.2154 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

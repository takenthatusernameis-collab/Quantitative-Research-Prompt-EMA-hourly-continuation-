# EMA Hourly Continuation — CAT/USDT P50_89

**Symbol:** CAT/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 402 |
| net_profit_factor | 0.4213 |
| net_win_rate | 0.4055 |
| gross_profit_factor | 0.7378 |
| gross_win_rate | 0.4179 |
| sharpe_ratio | -7.3461 |
| sortino_ratio | -2.8338 |
| max_drawdown | 0.8432 |
| cagr | -0.7414 |
| net_avg_win | 37.6534 |
| net_avg_loss | -60.9594 |
| avg_hold_time_bars | 5.2761 |
| exposure | 0.1767 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

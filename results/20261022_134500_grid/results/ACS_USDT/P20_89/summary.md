# EMA Hourly Continuation — ACS/USDT P20_89

**Symbol:** ACS/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 537 |
| net_profit_factor | 0.2972 |
| net_win_rate | 0.3371 |
| gross_profit_factor | 0.4911 |
| gross_win_rate | 0.3482 |
| sharpe_ratio | -10.7439 |
| sortino_ratio | -4.7305 |
| max_drawdown | 0.9604 |
| cagr | -0.9023 |
| net_avg_win | 22.4271 |
| net_avg_loss | -38.3615 |
| avg_hold_time_bars | 9.5382 |
| exposure | 0.4233 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — ZEUS/USDT P50_89

**Symbol:** ZEUS/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 548 |
| net_profit_factor | 0.4545 |
| net_win_rate | 0.3376 |
| gross_profit_factor | 0.7143 |
| gross_win_rate | 0.3485 |
| sharpe_ratio | -10.5585 |
| sortino_ratio | -4.6888 |
| max_drawdown | 0.9628 |
| cagr | -0.9029 |
| net_avg_win | 43.1864 |
| net_avg_loss | -48.4289 |
| avg_hold_time_bars | 3.7117 |
| exposure | 0.1695 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

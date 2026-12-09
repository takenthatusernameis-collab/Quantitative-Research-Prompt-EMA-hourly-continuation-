# EMA Hourly Continuation — ZEUS/USDT P12_89

**Symbol:** ZEUS/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 649 |
| net_profit_factor | 0.5673 |
| net_win_rate | 0.3883 |
| gross_profit_factor | 0.7917 |
| gross_win_rate | 0.3898 |
| sharpe_ratio | -8.5314 |
| sortino_ratio | -4.1083 |
| max_drawdown | 0.9413 |
| cagr | -0.8608 |
| net_avg_win | 48.5385 |
| net_avg_loss | -54.3079 |
| avg_hold_time_bars | 9.5316 |
| exposure | 0.5155 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

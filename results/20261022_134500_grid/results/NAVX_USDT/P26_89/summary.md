# EMA Hourly Continuation — NAVX/USDT P26_89

**Symbol:** NAVX/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 402 |
| net_profit_factor | 0.4155 |
| net_win_rate | 0.3955 |
| gross_profit_factor | 0.6299 |
| gross_win_rate | 0.4005 |
| sharpe_ratio | -6.6783 |
| sortino_ratio | -2.5656 |
| max_drawdown | 0.8189 |
| cagr | -0.6992 |
| net_avg_win | 36.0895 |
| net_avg_loss | -56.8285 |
| avg_hold_time_bars | 9.9254 |
| exposure | 0.3325 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

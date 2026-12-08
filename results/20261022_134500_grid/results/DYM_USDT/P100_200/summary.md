# EMA Hourly Continuation — DYM/USDT P100_200

**Symbol:** DYM/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 201 |
| net_profit_factor | 0.7482 |
| net_win_rate | 0.5124 |
| gross_profit_factor | 1.0860 |
| gross_win_rate | 0.5174 |
| sharpe_ratio | -1.8138 |
| sortino_ratio | -0.4955 |
| max_drawdown | 0.3434 |
| cagr | -0.2072 |
| net_avg_win | 78.5911 |
| net_avg_loss | -110.4021 |
| avg_hold_time_bars | 10.2488 |
| exposure | 0.1717 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — DYM/USDT P21_89

**Symbol:** DYM/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 348 |
| net_profit_factor | 0.6833 |
| net_win_rate | 0.4914 |
| gross_profit_factor | 1.0457 |
| gross_win_rate | 0.5115 |
| sharpe_ratio | -2.9601 |
| sortino_ratio | -1.0617 |
| max_drawdown | 0.4971 |
| cagr | -0.3906 |
| net_avg_win | 62.1445 |
| net_avg_loss | -87.8674 |
| avg_hold_time_bars | 14.4339 |
| exposure | 0.4186 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

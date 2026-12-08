# EMA Hourly Continuation — PONKE/USDT P21_89

**Symbol:** PONKE/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 493 |
| net_profit_factor | 0.4993 |
| net_win_rate | 0.3895 |
| gross_profit_factor | 0.7820 |
| gross_win_rate | 0.3955 |
| sharpe_ratio | -7.7564 |
| sortino_ratio | -3.2535 |
| max_drawdown | 0.8868 |
| cagr | -0.7922 |
| net_avg_win | 46.0002 |
| net_avg_loss | -58.7701 |
| avg_hold_time_bars | 10.2069 |
| exposure | 0.4159 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

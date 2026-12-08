# EMA Hourly Continuation — GLMR/USDT P12_89

**Symbol:** GLMR/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 439 |
| net_profit_factor | 0.4596 |
| net_win_rate | 0.3918 |
| gross_profit_factor | 0.6821 |
| gross_win_rate | 0.4055 |
| sharpe_ratio | -6.7655 |
| sortino_ratio | -2.6982 |
| max_drawdown | 0.8376 |
| cagr | -0.7232 |
| net_avg_win | 40.9342 |
| net_avg_loss | -57.3743 |
| avg_hold_time_bars | 15.6697 |
| exposure | 0.5733 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

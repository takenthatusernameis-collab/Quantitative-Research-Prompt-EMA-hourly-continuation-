# EMA Hourly Continuation — POLS/USDT P55_89

**Symbol:** POLS/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 481 |
| net_profit_factor | 0.3271 |
| net_win_rate | 0.3243 |
| gross_profit_factor | 0.6342 |
| gross_win_rate | 0.3451 |
| sharpe_ratio | -11.1785 |
| sortino_ratio | -4.7268 |
| max_drawdown | 0.9603 |
| cagr | -0.9037 |
| net_avg_win | 29.9019 |
| net_avg_loss | -43.8742 |
| avg_hold_time_bars | 4.9605 |
| exposure | 0.1988 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

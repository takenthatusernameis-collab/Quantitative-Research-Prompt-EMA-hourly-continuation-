# EMA Hourly Continuation — GODS/USDT P50_89

**Symbol:** GODS/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 295 |
| net_profit_factor | 0.3700 |
| net_win_rate | 0.4203 |
| gross_profit_factor | 0.7823 |
| gross_win_rate | 0.4542 |
| sharpe_ratio | -6.6529 |
| sortino_ratio | -2.1703 |
| max_drawdown | 0.7841 |
| cagr | -0.6713 |
| net_avg_win | 37.0482 |
| net_avg_loss | -72.6033 |
| avg_hold_time_bars | 6.9525 |
| exposure | 0.1709 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

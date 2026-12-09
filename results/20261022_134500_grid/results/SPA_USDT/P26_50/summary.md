# EMA Hourly Continuation — SPA/USDT P26_50

**Symbol:** SPA/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 484 |
| net_profit_factor | 0.2832 |
| net_win_rate | 0.3740 |
| gross_profit_factor | 0.6759 |
| gross_win_rate | 0.4029 |
| sharpe_ratio | -10.3462 |
| sortino_ratio | -4.3918 |
| max_drawdown | 0.9526 |
| cagr | -0.8906 |
| net_avg_win | 20.7706 |
| net_avg_loss | -43.8169 |
| avg_hold_time_bars | 5.4256 |
| exposure | 0.2188 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

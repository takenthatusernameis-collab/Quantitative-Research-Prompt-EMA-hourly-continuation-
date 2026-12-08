# EMA Hourly Continuation — WOD/USDT P12_26

**Symbol:** WOD/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 669 |
| net_profit_factor | 0.1975 |
| net_win_rate | 0.3886 |
| gross_profit_factor | 0.7062 |
| gross_win_rate | 0.4185 |
| sharpe_ratio | -12.2253 |
| sortino_ratio | -5.9523 |
| max_drawdown | 0.9896 |
| cagr | -0.9637 |
| net_avg_win | 9.3633 |
| net_avg_loss | -30.1420 |
| avg_hold_time_bars | 3.3528 |
| exposure | 0.1869 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

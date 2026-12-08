# EMA Hourly Continuation — WOD/USDT P21_34

**Symbol:** WOD/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 554 |
| net_profit_factor | 0.2345 |
| net_win_rate | 0.3773 |
| gross_profit_factor | 0.7896 |
| gross_win_rate | 0.4134 |
| sharpe_ratio | -11.3112 |
| sortino_ratio | -5.0600 |
| max_drawdown | 0.9774 |
| cagr | -0.9361 |
| net_avg_win | 14.3204 |
| net_avg_loss | -36.9908 |
| avg_hold_time_bars | 3.2148 |
| exposure | 0.1484 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

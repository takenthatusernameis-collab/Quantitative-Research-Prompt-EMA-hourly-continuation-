# EMA Hourly Continuation — WOD/USDT P20_50

**Symbol:** WOD/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 500 |
| net_profit_factor | 0.3921 |
| net_win_rate | 0.4200 |
| gross_profit_factor | 0.8908 |
| gross_win_rate | 0.4460 |
| sharpe_ratio | -7.9385 |
| sortino_ratio | -3.3378 |
| max_drawdown | 0.9065 |
| cagr | -0.8195 |
| net_avg_win | 27.7703 |
| net_avg_loss | -51.2874 |
| avg_hold_time_bars | 6.0380 |
| exposure | 0.2516 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

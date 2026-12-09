# EMA Hourly Continuation — BRISE/USDT P21_55

**Symbol:** BRISE/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 686 |
| net_profit_factor | 0.3111 |
| net_win_rate | 0.3149 |
| gross_profit_factor | 0.5255 |
| gross_win_rate | 0.3149 |
| sharpe_ratio | -12.9465 |
| sortino_ratio | -6.5702 |
| max_drawdown | 0.9858 |
| cagr | -0.9550 |
| net_avg_win | 20.6124 |
| net_avg_loss | -30.4452 |
| avg_hold_time_bars | 3.9446 |
| exposure | 0.2255 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

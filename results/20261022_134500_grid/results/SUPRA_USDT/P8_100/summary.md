# EMA Hourly Continuation — SUPRA/USDT P8_100

**Symbol:** SUPRA/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 602 |
| net_profit_factor | 0.6091 |
| net_win_rate | 0.4120 |
| gross_profit_factor | 0.8153 |
| gross_win_rate | 0.4153 |
| sharpe_ratio | -6.5884 |
| sortino_ratio | -3.0616 |
| max_drawdown | 0.8747 |
| cagr | -0.7683 |
| net_avg_win | 54.3499 |
| net_avg_loss | -62.5118 |
| avg_hold_time_bars | 10.6362 |
| exposure | 0.5336 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

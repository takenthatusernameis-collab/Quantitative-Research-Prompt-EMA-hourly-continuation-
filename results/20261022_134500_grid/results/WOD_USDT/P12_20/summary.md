# EMA Hourly Continuation — WOD/USDT P12_20

**Symbol:** WOD/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 696 |
| net_profit_factor | 0.1217 |
| net_win_rate | 0.3606 |
| gross_profit_factor | 0.6030 |
| gross_win_rate | 0.3894 |
| sharpe_ratio | -14.5413 |
| sortino_ratio | -7.3470 |
| max_drawdown | 0.9969 |
| cagr | -0.9853 |
| net_avg_win | 5.5046 |
| net_avg_loss | -25.5071 |
| avg_hold_time_bars | 2.7342 |
| exposure | 0.1586 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

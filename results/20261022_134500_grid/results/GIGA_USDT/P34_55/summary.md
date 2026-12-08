# EMA Hourly Continuation — GIGA/USDT P34_55

**Symbol:** GIGA/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 467 |
| net_profit_factor | 0.4783 |
| net_win_rate | 0.4047 |
| gross_profit_factor | 0.8655 |
| gross_win_rate | 0.4197 |
| sharpe_ratio | -8.1910 |
| sortino_ratio | -3.3588 |
| max_drawdown | 0.9048 |
| cagr | -0.8115 |
| net_avg_win | 43.6609 |
| net_avg_loss | -62.0629 |
| avg_hold_time_bars | 3.9058 |
| exposure | 0.1508 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — MORPHO/USDT P34_144

**Symbol:** MORPHO/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 300 |
| net_profit_factor | 0.4976 |
| net_win_rate | 0.4467 |
| gross_profit_factor | 0.7776 |
| gross_win_rate | 0.4533 |
| sharpe_ratio | -4.5558 |
| sortino_ratio | -1.5090 |
| max_drawdown | 0.6397 |
| cagr | -0.5127 |
| net_avg_win | 46.3011 |
| net_avg_loss | -75.1105 |
| avg_hold_time_bars | 13.4333 |
| exposure | 0.3358 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

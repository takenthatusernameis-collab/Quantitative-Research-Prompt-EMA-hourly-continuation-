# EMA Hourly Continuation — ALEPH/USDT P26_144

**Symbol:** ALEPH/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 308 |
| net_profit_factor | 0.5793 |
| net_win_rate | 0.4643 |
| gross_profit_factor | 0.8959 |
| gross_win_rate | 0.4773 |
| sharpe_ratio | -3.8594 |
| sortino_ratio | -1.2796 |
| max_drawdown | 0.5844 |
| cagr | -0.4609 |
| net_avg_win | 54.9832 |
| net_avg_loss | -82.2574 |
| avg_hold_time_bars | 13.2857 |
| exposure | 0.3410 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

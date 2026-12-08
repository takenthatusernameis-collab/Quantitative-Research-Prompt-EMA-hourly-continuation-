# EMA Hourly Continuation — WOD/USDT P55_144

**Symbol:** WOD/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 273 |
| net_profit_factor | 0.4473 |
| net_win_rate | 0.4212 |
| gross_profit_factor | 0.7558 |
| gross_win_rate | 0.4286 |
| sharpe_ratio | -5.1435 |
| sortino_ratio | -1.6069 |
| max_drawdown | 0.6603 |
| cagr | -0.5454 |
| net_avg_win | 46.4752 |
| net_avg_loss | -75.6188 |
| avg_hold_time_bars | 12.1136 |
| exposure | 0.2756 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — ACT/USDT P34_144

**Symbol:** ACT/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 238 |
| net_profit_factor | 0.6348 |
| net_win_rate | 0.4622 |
| gross_profit_factor | 0.8577 |
| gross_win_rate | 0.4622 |
| sharpe_ratio | -2.9030 |
| sortino_ratio | -0.8503 |
| max_drawdown | 0.4493 |
| cagr | -0.3329 |
| net_avg_win | 67.2809 |
| net_avg_loss | -91.0762 |
| avg_hold_time_bars | 20.5798 |
| exposure | 0.4082 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

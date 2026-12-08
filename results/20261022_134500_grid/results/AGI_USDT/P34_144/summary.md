# EMA Hourly Continuation — AGI/USDT P34_144

**Symbol:** AGI/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 233 |
| net_profit_factor | 0.7453 |
| net_win_rate | 0.5064 |
| gross_profit_factor | 1.0741 |
| gross_win_rate | 0.5150 |
| sharpe_ratio | -1.8607 |
| sortino_ratio | -0.5483 |
| max_drawdown | 0.3443 |
| cagr | -0.2245 |
| net_avg_win | 72.9180 |
| net_avg_loss | -100.3915 |
| avg_hold_time_bars | 21.6309 |
| exposure | 0.4200 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

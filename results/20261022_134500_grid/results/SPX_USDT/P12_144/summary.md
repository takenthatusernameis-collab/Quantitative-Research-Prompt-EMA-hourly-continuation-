# EMA Hourly Continuation — SPX/USDT P12_144

**Symbol:** SPX/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 275 |
| net_profit_factor | 0.5791 |
| net_win_rate | 0.4400 |
| gross_profit_factor | 0.7907 |
| gross_win_rate | 0.4400 |
| sharpe_ratio | -3.9461 |
| sortino_ratio | -1.2338 |
| max_drawdown | 0.5633 |
| cagr | -0.4512 |
| net_avg_win | 64.0528 |
| net_avg_loss | -86.9071 |
| avg_hold_time_bars | 30.0109 |
| exposure | 0.6821 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

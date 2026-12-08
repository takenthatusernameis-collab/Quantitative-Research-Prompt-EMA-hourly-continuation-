# EMA Hourly Continuation — VERONA/USDT P12_144

**Symbol:** VERONA/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 289 |
| net_profit_factor | 0.4608 |
| net_win_rate | 0.3945 |
| gross_profit_factor | 0.6712 |
| gross_win_rate | 0.4014 |
| sharpe_ratio | -5.3713 |
| sortino_ratio | -1.7088 |
| max_drawdown | 0.6906 |
| cagr | -0.5723 |
| net_avg_win | 51.5424 |
| net_avg_loss | -72.8683 |
| avg_hold_time_bars | 23.6920 |
| exposure | 0.5706 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

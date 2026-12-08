# EMA Hourly Continuation — SUPRA/USDT P12_144

**Symbol:** SUPRA/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 451 |
| net_profit_factor | 0.6047 |
| net_win_rate | 0.4346 |
| gross_profit_factor | 0.8245 |
| gross_win_rate | 0.4368 |
| sharpe_ratio | -5.0990 |
| sortino_ratio | -2.0386 |
| max_drawdown | 0.7491 |
| cagr | -0.6292 |
| net_avg_win | 57.9870 |
| net_avg_loss | -73.7099 |
| avg_hold_time_bars | 15.3415 |
| exposure | 0.5766 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

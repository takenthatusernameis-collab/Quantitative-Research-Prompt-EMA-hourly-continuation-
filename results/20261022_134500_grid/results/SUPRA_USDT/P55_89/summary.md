# EMA Hourly Continuation — SUPRA/USDT P55_89

**Symbol:** SUPRA/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 442 |
| net_profit_factor | 0.3925 |
| net_win_rate | 0.3756 |
| gross_profit_factor | 0.6326 |
| gross_win_rate | 0.3801 |
| sharpe_ratio | -8.5864 |
| sortino_ratio | -3.4307 |
| max_drawdown | 0.9090 |
| cagr | -0.8217 |
| net_avg_win | 35.2500 |
| net_avg_loss | -54.0173 |
| avg_hold_time_bars | 3.5950 |
| exposure | 0.1324 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

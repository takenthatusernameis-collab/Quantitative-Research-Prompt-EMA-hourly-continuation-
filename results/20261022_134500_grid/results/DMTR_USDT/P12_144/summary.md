# EMA Hourly Continuation — DMTR/USDT P12_144

**Symbol:** DMTR/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 294 |
| net_profit_factor | 0.5823 |
| net_win_rate | 0.4422 |
| gross_profit_factor | 0.8215 |
| gross_win_rate | 0.4490 |
| sharpe_ratio | -4.0058 |
| sortino_ratio | -1.3120 |
| max_drawdown | 0.6048 |
| cagr | -0.4600 |
| net_avg_win | 61.1195 |
| net_avg_loss | -83.2082 |
| avg_hold_time_bars | 23.5578 |
| exposure | 0.5772 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

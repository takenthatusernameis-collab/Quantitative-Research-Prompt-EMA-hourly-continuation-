# EMA Hourly Continuation — HEART/USDT P100_144

**Symbol:** HEART/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 343 |
| net_profit_factor | 0.5040 |
| net_win_rate | 0.4402 |
| gross_profit_factor | 0.8326 |
| gross_win_rate | 0.4490 |
| sharpe_ratio | -4.0238 |
| sortino_ratio | -1.0432 |
| max_drawdown | 0.7457 |
| cagr | -0.4022 |
| net_avg_win | 48.8158 |
| net_avg_loss | -76.1668 |
| avg_hold_time_bars | 7.8309 |
| exposure | 0.1221 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

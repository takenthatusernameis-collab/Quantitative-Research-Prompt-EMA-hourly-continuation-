# EMA Hourly Continuation — AVAIL/USDT P20_144

**Symbol:** AVAIL/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 309 |
| net_profit_factor | 0.4050 |
| net_win_rate | 0.3883 |
| gross_profit_factor | 0.5986 |
| gross_win_rate | 0.3948 |
| sharpe_ratio | -5.8893 |
| sortino_ratio | -1.9608 |
| max_drawdown | 0.7476 |
| cagr | -0.6107 |
| net_avg_win | 41.1472 |
| net_avg_loss | -64.5031 |
| avg_hold_time_bars | 20.6019 |
| exposure | 0.5305 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

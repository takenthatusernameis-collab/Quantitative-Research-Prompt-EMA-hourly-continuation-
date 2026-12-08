# EMA Hourly Continuation — DYM/USDT P8_12

**Symbol:** DYM/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 837 |
| net_profit_factor | 0.3061 |
| net_win_rate | 0.4050 |
| gross_profit_factor | 0.8191 |
| gross_win_rate | 0.4540 |
| sharpe_ratio | -13.6903 |
| sortino_ratio | -7.6591 |
| max_drawdown | 0.9957 |
| cagr | -0.9806 |
| net_avg_win | 12.9545 |
| net_avg_loss | -28.8083 |
| avg_hold_time_bars | 2.8112 |
| exposure | 0.1961 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

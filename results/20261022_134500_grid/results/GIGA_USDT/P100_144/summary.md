# EMA Hourly Continuation — GIGA/USDT P100_144

**Symbol:** GIGA/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 274 |
| net_profit_factor | 0.4559 |
| net_win_rate | 0.4051 |
| gross_profit_factor | 0.7716 |
| gross_win_rate | 0.4161 |
| sharpe_ratio | -5.7077 |
| sortino_ratio | -1.7988 |
| max_drawdown | 0.7117 |
| cagr | -0.5820 |
| net_avg_win | 52.8502 |
| net_avg_loss | -78.9492 |
| avg_hold_time_bars | 4.6715 |
| exposure | 0.1058 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — TLOS/USDT P20_144

**Symbol:** TLOS/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 205 |
| net_profit_factor | 0.6116 |
| net_win_rate | 0.4829 |
| gross_profit_factor | 0.9649 |
| gross_win_rate | 0.4927 |
| sharpe_ratio | -2.9969 |
| sortino_ratio | -0.8108 |
| max_drawdown | 0.4423 |
| cagr | -0.3302 |
| net_avg_win | 67.1944 |
| net_avg_loss | -102.6157 |
| avg_hold_time_bars | 30.7902 |
| exposure | 0.5260 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

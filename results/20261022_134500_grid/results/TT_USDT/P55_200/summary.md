# EMA Hourly Continuation — TT/USDT P55_200

**Symbol:** TT/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 560 |
| net_profit_factor | 0.3636 |
| net_win_rate | 0.3143 |
| gross_profit_factor | 0.5809 |
| gross_win_rate | 0.3196 |
| sharpe_ratio | -8.1697 |
| sortino_ratio | -2.7134 |
| max_drawdown | 0.9660 |
| cagr | -0.7334 |
| net_avg_win | 31.3072 |
| net_avg_loss | -39.4630 |
| avg_hold_time_bars | 17.4018 |
| exposure | 0.4410 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

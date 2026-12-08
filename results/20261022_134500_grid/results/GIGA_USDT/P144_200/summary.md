# EMA Hourly Continuation — GIGA/USDT P144_200

**Symbol:** GIGA/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 227 |
| net_profit_factor | 0.5278 |
| net_win_rate | 0.4537 |
| gross_profit_factor | 0.9145 |
| gross_win_rate | 0.4670 |
| sharpe_ratio | -4.0390 |
| sortino_ratio | -1.1545 |
| max_drawdown | 0.5649 |
| cagr | -0.4263 |
| net_avg_win | 58.1478 |
| net_avg_loss | -91.5079 |
| avg_hold_time_bars | 5.4273 |
| exposure | 0.1018 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

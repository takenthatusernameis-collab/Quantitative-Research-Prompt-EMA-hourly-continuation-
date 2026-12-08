# EMA Hourly Continuation — KAIA/USDT P55_200

**Symbol:** KAIA/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 219 |
| net_profit_factor | 0.5189 |
| net_win_rate | 0.4840 |
| gross_profit_factor | 0.9657 |
| gross_win_rate | 0.5023 |
| sharpe_ratio | -3.8625 |
| sortino_ratio | -1.0837 |
| max_drawdown | 0.5509 |
| cagr | -0.4120 |
| net_avg_win | 52.8976 |
| net_avg_loss | -95.6178 |
| avg_hold_time_bars | 22.6712 |
| exposure | 0.4104 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

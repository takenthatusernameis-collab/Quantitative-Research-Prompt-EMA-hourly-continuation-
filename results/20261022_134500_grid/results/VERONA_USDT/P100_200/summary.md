# EMA Hourly Continuation — VERONA/USDT P100_200

**Symbol:** VERONA/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 190 |
| net_profit_factor | 0.5480 |
| net_win_rate | 0.4263 |
| gross_profit_factor | 0.7807 |
| gross_win_rate | 0.4316 |
| sharpe_ratio | -3.4768 |
| sortino_ratio | -0.9195 |
| max_drawdown | 0.4397 |
| cagr | -0.3449 |
| net_avg_win | 65.8250 |
| net_avg_loss | -89.2556 |
| avg_hold_time_bars | 10.4211 |
| exposure | 0.1650 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

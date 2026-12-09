# EMA Hourly Continuation — ALEPH/USDT P55_200

**Symbol:** ALEPH/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 257 |
| net_profit_factor | 0.4988 |
| net_win_rate | 0.4397 |
| gross_profit_factor | 0.7407 |
| gross_win_rate | 0.4436 |
| sharpe_ratio | -4.2416 |
| sortino_ratio | -1.2931 |
| max_drawdown | 0.5915 |
| cagr | -0.4614 |
| net_avg_win | 50.3273 |
| net_avg_loss | -79.1806 |
| avg_hold_time_bars | 13.6965 |
| exposure | 0.2933 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

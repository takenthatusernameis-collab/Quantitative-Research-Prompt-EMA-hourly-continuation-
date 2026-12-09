# EMA Hourly Continuation — ALEPH/USDT P20_144

**Symbol:** ALEPH/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.5409 |
| net_win_rate | 0.4603 |
| gross_profit_factor | 0.8354 |
| gross_win_rate | 0.4667 |
| sharpe_ratio | -4.1934 |
| sortino_ratio | -1.3838 |
| max_drawdown | 0.6241 |
| cagr | -0.4992 |
| net_avg_win | 49.7407 |
| net_avg_loss | -78.4397 |
| avg_hold_time_bars | 15.4667 |
| exposure | 0.4060 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

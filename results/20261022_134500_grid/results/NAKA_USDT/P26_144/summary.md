# EMA Hourly Continuation — NAKA/USDT P26_144

**Symbol:** NAKA/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 241 |
| net_profit_factor | 0.6685 |
| net_win_rate | 0.4772 |
| gross_profit_factor | 0.9873 |
| gross_win_rate | 0.4938 |
| sharpe_ratio | -2.8297 |
| sortino_ratio | -0.8331 |
| max_drawdown | 0.4670 |
| cagr | -0.3292 |
| net_avg_win | 73.8684 |
| net_avg_loss | -100.8494 |
| avg_hold_time_bars | 26.0788 |
| exposure | 0.5238 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

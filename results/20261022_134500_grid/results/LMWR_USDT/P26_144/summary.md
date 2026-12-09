# EMA Hourly Continuation — LMWR/USDT P26_144

**Symbol:** LMWR/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 373 |
| net_profit_factor | 0.4955 |
| net_win_rate | 0.4316 |
| gross_profit_factor | 0.7534 |
| gross_win_rate | 0.4477 |
| sharpe_ratio | -5.3225 |
| sortino_ratio | -1.9404 |
| max_drawdown | 0.7468 |
| cagr | -0.6124 |
| net_avg_win | 44.3429 |
| net_avg_loss | -67.9664 |
| avg_hold_time_bars | 15.7641 |
| exposure | 0.4900 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

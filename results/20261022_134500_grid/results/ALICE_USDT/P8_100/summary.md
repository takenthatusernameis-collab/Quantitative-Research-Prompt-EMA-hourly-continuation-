# EMA Hourly Continuation — ALICE/USDT P8_100

**Symbol:** ALICE/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 472 |
| net_profit_factor | 0.5283 |
| net_win_rate | 0.4470 |
| gross_profit_factor | 0.7793 |
| gross_win_rate | 0.4555 |
| sharpe_ratio | -5.4226 |
| sortino_ratio | -2.2299 |
| max_drawdown | 0.7847 |
| cagr | -0.6591 |
| net_avg_win | 40.9229 |
| net_avg_loss | -62.6256 |
| avg_hold_time_bars | 15.2140 |
| exposure | 0.5984 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

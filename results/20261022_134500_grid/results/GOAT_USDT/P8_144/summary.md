# EMA Hourly Continuation — GOAT/USDT P8_144

**Symbol:** GOAT/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 234 |
| net_profit_factor | 0.7466 |
| net_win_rate | 0.5128 |
| gross_profit_factor | 1.0883 |
| gross_win_rate | 0.5214 |
| sharpe_ratio | -1.8172 |
| sortino_ratio | -0.5283 |
| max_drawdown | 0.3545 |
| cagr | -0.2230 |
| net_avg_win | 72.2488 |
| net_avg_loss | -101.8638 |
| avg_hold_time_bars | 40.0769 |
| exposure | 0.7751 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

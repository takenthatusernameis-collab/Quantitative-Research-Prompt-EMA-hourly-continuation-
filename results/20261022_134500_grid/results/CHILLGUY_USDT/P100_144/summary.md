# EMA Hourly Continuation — CHILLGUY/USDT P100_144

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 277 |
| net_profit_factor | 0.5482 |
| net_win_rate | 0.4513 |
| gross_profit_factor | 0.8345 |
| gross_win_rate | 0.4657 |
| sharpe_ratio | -4.0347 |
| sortino_ratio | -1.2974 |
| max_drawdown | 0.5642 |
| cagr | -0.4507 |
| net_avg_win | 54.3392 |
| net_avg_loss | -81.5162 |
| avg_hold_time_bars | 5.5090 |
| exposure | 0.1272 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

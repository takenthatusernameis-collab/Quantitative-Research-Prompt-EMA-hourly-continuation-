# EMA Hourly Continuation — MORPHO/USDT P20_144

**Symbol:** MORPHO/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 305 |
| net_profit_factor | 0.5008 |
| net_win_rate | 0.4328 |
| gross_profit_factor | 0.7529 |
| gross_win_rate | 0.4426 |
| sharpe_ratio | -4.7304 |
| sortino_ratio | -1.5661 |
| max_drawdown | 0.6563 |
| cagr | -0.5323 |
| net_avg_win | 49.1631 |
| net_avg_loss | -74.9016 |
| avg_hold_time_bars | 19.3574 |
| exposure | 0.4920 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — BANANA/USDT P50_144

**Symbol:** BANANA/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 261 |
| net_profit_factor | 0.6520 |
| net_win_rate | 0.4943 |
| gross_profit_factor | 0.9800 |
| gross_win_rate | 0.4981 |
| sharpe_ratio | -2.8369 |
| sortino_ratio | -0.8654 |
| max_drawdown | 0.4746 |
| cagr | -0.3415 |
| net_avg_win | 63.6488 |
| net_avg_loss | -95.4074 |
| avg_hold_time_bars | 16.7854 |
| exposure | 0.3622 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

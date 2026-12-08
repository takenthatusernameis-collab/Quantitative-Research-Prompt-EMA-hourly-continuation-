# EMA Hourly Continuation — BANANA/USDT P12_144

**Symbol:** BANANA/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 246 |
| net_profit_factor | 0.7002 |
| net_win_rate | 0.5122 |
| gross_profit_factor | 1.0463 |
| gross_win_rate | 0.5163 |
| sharpe_ratio | -2.2558 |
| sortino_ratio | -0.6655 |
| max_drawdown | 0.4012 |
| cagr | -0.2786 |
| net_avg_win | 67.2630 |
| net_avg_loss | -100.8693 |
| avg_hold_time_bars | 34.5447 |
| exposure | 0.7025 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

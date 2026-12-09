# EMA Hourly Continuation — SWELL/USDT P55_144

**Symbol:** SWELL/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 337 |
| net_profit_factor | 0.5302 |
| net_win_rate | 0.4303 |
| gross_profit_factor | 0.7817 |
| gross_win_rate | 0.4303 |
| sharpe_ratio | -5.1994 |
| sortino_ratio | -1.8188 |
| max_drawdown | 0.7199 |
| cagr | -0.5810 |
| net_avg_win | 54.1857 |
| net_avg_loss | -77.1816 |
| avg_hold_time_bars | 9.3769 |
| exposure | 0.2633 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — FORT/USDT P12_144

**Symbol:** FORT/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 399 |
| net_profit_factor | 0.4939 |
| net_win_rate | 0.4135 |
| gross_profit_factor | 0.7154 |
| gross_win_rate | 0.4160 |
| sharpe_ratio | -5.7043 |
| sortino_ratio | -2.1561 |
| max_drawdown | 0.7628 |
| cagr | -0.6408 |
| net_avg_win | 44.7570 |
| net_avg_loss | -63.9015 |
| avg_hold_time_bars | 15.8195 |
| exposure | 0.5218 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

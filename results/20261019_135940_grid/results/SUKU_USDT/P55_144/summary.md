# EMA Hourly Continuation — SUKU/USDT P55_144

**Symbol:** SUKU/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 531 |
| net_profit_factor | 0.5403 |
| net_win_rate | 0.4162 |
| gross_profit_factor | 0.8573 |
| gross_win_rate | 0.4256 |
| sharpe_ratio | -5.4138 |
| sortino_ratio | -1.7624 |
| max_drawdown | 0.8806 |
| cagr | -0.5692 |
| net_avg_win | 46.7607 |
| net_avg_loss | -61.7018 |
| avg_hold_time_bars | 11.0546 |
| exposure | 0.2668 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

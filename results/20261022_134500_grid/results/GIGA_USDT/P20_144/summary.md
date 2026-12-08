# EMA Hourly Continuation — GIGA/USDT P20_144

**Symbol:** GIGA/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 313 |
| net_profit_factor | 0.6173 |
| net_win_rate | 0.4441 |
| gross_profit_factor | 0.8315 |
| gross_win_rate | 0.4473 |
| sharpe_ratio | -3.8022 |
| sortino_ratio | -1.2841 |
| max_drawdown | 0.5752 |
| cagr | -0.4507 |
| net_avg_win | 65.3130 |
| net_avg_loss | -84.5185 |
| avg_hold_time_bars | 20.6262 |
| exposure | 0.5336 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

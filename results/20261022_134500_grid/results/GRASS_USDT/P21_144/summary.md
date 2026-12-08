# EMA Hourly Continuation — GRASS/USDT P21_144

**Symbol:** GRASS/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 299 |
| net_profit_factor | 0.4862 |
| net_win_rate | 0.4114 |
| gross_profit_factor | 0.6701 |
| gross_win_rate | 0.4147 |
| sharpe_ratio | -4.7228 |
| sortino_ratio | -1.5401 |
| max_drawdown | 0.6403 |
| cagr | -0.5245 |
| net_avg_win | 49.1357 |
| net_avg_loss | -70.6335 |
| avg_hold_time_bars | 21.3211 |
| exposure | 0.5312 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

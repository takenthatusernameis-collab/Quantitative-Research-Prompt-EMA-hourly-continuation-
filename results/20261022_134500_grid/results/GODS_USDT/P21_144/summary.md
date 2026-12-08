# EMA Hourly Continuation — GODS/USDT P21_144

**Symbol:** GODS/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 262 |
| net_profit_factor | 0.6312 |
| net_win_rate | 0.4924 |
| gross_profit_factor | 0.9899 |
| gross_win_rate | 0.5038 |
| sharpe_ratio | -2.9849 |
| sortino_ratio | -0.9136 |
| max_drawdown | 0.4545 |
| cagr | -0.3576 |
| net_avg_win | 60.2906 |
| net_avg_loss | -92.6511 |
| avg_hold_time_bars | 21.0763 |
| exposure | 0.4602 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

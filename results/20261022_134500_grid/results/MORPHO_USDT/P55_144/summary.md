# EMA Hourly Continuation — MORPHO/USDT P55_144

**Symbol:** MORPHO/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 303 |
| net_profit_factor | 0.4429 |
| net_win_rate | 0.4422 |
| gross_profit_factor | 0.7303 |
| gross_win_rate | 0.4488 |
| sharpe_ratio | -5.1399 |
| sortino_ratio | -1.7143 |
| max_drawdown | 0.6761 |
| cagr | -0.5594 |
| net_avg_win | 40.0313 |
| net_avg_loss | -71.6594 |
| avg_hold_time_bars | 9.3960 |
| exposure | 0.2372 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

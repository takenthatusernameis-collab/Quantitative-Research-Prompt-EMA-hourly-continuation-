# EMA Hourly Continuation — MORPHO/USDT P50_144

**Symbol:** MORPHO/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 291 |
| net_profit_factor | 0.4709 |
| net_win_rate | 0.4467 |
| gross_profit_factor | 0.7648 |
| gross_win_rate | 0.4536 |
| sharpe_ratio | -4.8377 |
| sortino_ratio | -1.5822 |
| max_drawdown | 0.6541 |
| cagr | -0.5309 |
| net_avg_win | 44.1916 |
| net_avg_loss | -75.7692 |
| avg_hold_time_bars | 11.4330 |
| exposure | 0.2772 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

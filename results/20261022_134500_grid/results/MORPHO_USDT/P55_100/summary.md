# EMA Hourly Continuation — MORPHO/USDT P55_100

**Symbol:** MORPHO/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 363 |
| net_profit_factor | 0.3161 |
| net_win_rate | 0.3719 |
| gross_profit_factor | 0.6229 |
| gross_win_rate | 0.3939 |
| sharpe_ratio | -8.3867 |
| sortino_ratio | -3.0403 |
| max_drawdown | 0.8818 |
| cagr | -0.7867 |
| net_avg_win | 30.1098 |
| net_avg_loss | -56.4044 |
| avg_hold_time_bars | 5.2507 |
| exposure | 0.1588 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

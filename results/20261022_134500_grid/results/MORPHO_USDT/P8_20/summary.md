# EMA Hourly Continuation — MORPHO/USDT P8_20

**Symbol:** MORPHO/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 918 |
| net_profit_factor | 0.3333 |
| net_win_rate | 0.4063 |
| gross_profit_factor | 0.7753 |
| gross_win_rate | 0.4434 |
| sharpe_ratio | -13.0828 |
| sortino_ratio | -7.5780 |
| max_drawdown | 0.9951 |
| cagr | -0.9790 |
| net_avg_win | 13.3377 |
| net_avg_loss | -27.3847 |
| avg_hold_time_bars | 2.7266 |
| exposure | 0.2086 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

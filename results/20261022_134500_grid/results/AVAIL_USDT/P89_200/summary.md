# EMA Hourly Continuation — AVAIL/USDT P89_200

**Symbol:** AVAIL/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 191 |
| net_profit_factor | 0.3437 |
| net_win_rate | 0.3822 |
| gross_profit_factor | 0.5290 |
| gross_win_rate | 0.3822 |
| sharpe_ratio | -5.1626 |
| sortino_ratio | -1.3537 |
| max_drawdown | 0.6276 |
| cagr | -0.4856 |
| net_avg_win | 42.8735 |
| net_avg_loss | -77.1755 |
| avg_hold_time_bars | 14.7801 |
| exposure | 0.2352 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — BRISE/USDT P20_55

**Symbol:** BRISE/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 693 |
| net_profit_factor | 0.3138 |
| net_win_rate | 0.3175 |
| gross_profit_factor | 0.5223 |
| gross_win_rate | 0.3175 |
| sharpe_ratio | -12.8443 |
| sortino_ratio | -6.5464 |
| max_drawdown | 0.9856 |
| cagr | -0.9544 |
| net_avg_win | 20.4815 |
| net_avg_loss | -30.3597 |
| avg_hold_time_bars | 4.0851 |
| exposure | 0.2359 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

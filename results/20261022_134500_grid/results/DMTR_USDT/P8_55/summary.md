# EMA Hourly Continuation — DMTR/USDT P8_55

**Symbol:** DMTR/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 534 |
| net_profit_factor | 0.5457 |
| net_win_rate | 0.4588 |
| gross_profit_factor | 0.9008 |
| gross_win_rate | 0.4775 |
| sharpe_ratio | -5.6475 |
| sortino_ratio | -2.4761 |
| max_drawdown | 0.8180 |
| cagr | -0.7009 |
| net_avg_win | 39.6394 |
| net_avg_loss | -61.5834 |
| avg_hold_time_bars | 9.7416 |
| exposure | 0.4335 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

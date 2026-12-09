# EMA Hourly Continuation — SWELL/USDT P8_200

**Symbol:** SWELL/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 313 |
| net_profit_factor | 0.4449 |
| net_win_rate | 0.3578 |
| gross_profit_factor | 0.6302 |
| gross_win_rate | 0.3642 |
| sharpe_ratio | -6.5874 |
| sortino_ratio | -2.2106 |
| max_drawdown | 0.7750 |
| cagr | -0.6573 |
| net_avg_win | 55.0569 |
| net_avg_loss | -68.9541 |
| avg_hold_time_bars | 27.5783 |
| exposure | 0.7193 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

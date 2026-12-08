# EMA Hourly Continuation — TOSHI/USDT P34_89

**Symbol:** TOSHI/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 395 |
| net_profit_factor | 0.5606 |
| net_win_rate | 0.4532 |
| gross_profit_factor | 0.9367 |
| gross_win_rate | 0.4709 |
| sharpe_ratio | -5.5493 |
| sortino_ratio | -2.0755 |
| max_drawdown | 0.7583 |
| cagr | -0.6424 |
| net_avg_win | 54.0416 |
| net_avg_loss | -79.8906 |
| avg_hold_time_bars | 7.0557 |
| exposure | 0.2303 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — STORJ/USDT P55_200

**Symbol:** STORJ/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 222 |
| net_profit_factor | 0.6360 |
| net_win_rate | 0.4820 |
| gross_profit_factor | 0.9213 |
| gross_win_rate | 0.4865 |
| sharpe_ratio | -2.6656 |
| sortino_ratio | -0.7600 |
| max_drawdown | 0.4298 |
| cagr | -0.3003 |
| net_avg_win | 63.1766 |
| net_avg_loss | -92.4182 |
| avg_hold_time_bars | 23.0631 |
| exposure | 0.4267 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

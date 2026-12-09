# EMA Hourly Continuation — SD/USDT P20_144

**Symbol:** SD/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.5209 |
| net_win_rate | 0.4222 |
| gross_profit_factor | 0.7445 |
| gross_win_rate | 0.4317 |
| sharpe_ratio | -4.6994 |
| sortino_ratio | -1.5737 |
| max_drawdown | 0.6631 |
| cagr | -0.5274 |
| net_avg_win | 52.7057 |
| net_avg_loss | -73.9387 |
| avg_hold_time_bars | 18.0254 |
| exposure | 0.4694 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

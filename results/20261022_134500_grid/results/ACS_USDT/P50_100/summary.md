# EMA Hourly Continuation — ACS/USDT P50_100

**Symbol:** ACS/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 465 |
| net_profit_factor | 0.2251 |
| net_win_rate | 0.3290 |
| gross_profit_factor | 0.4297 |
| gross_win_rate | 0.3634 |
| sharpe_ratio | -10.9253 |
| sortino_ratio | -4.5181 |
| max_drawdown | 0.9562 |
| cagr | -0.8961 |
| net_avg_win | 18.1586 |
| net_avg_loss | -39.5517 |
| avg_hold_time_bars | 7.3548 |
| exposure | 0.2827 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

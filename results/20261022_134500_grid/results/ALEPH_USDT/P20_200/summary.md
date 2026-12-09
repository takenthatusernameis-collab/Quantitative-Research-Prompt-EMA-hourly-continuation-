# EMA Hourly Continuation — ALEPH/USDT P20_200

**Symbol:** ALEPH/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 272 |
| net_profit_factor | 0.5110 |
| net_win_rate | 0.4338 |
| gross_profit_factor | 0.7663 |
| gross_win_rate | 0.4485 |
| sharpe_ratio | -4.2597 |
| sortino_ratio | -1.3289 |
| max_drawdown | 0.6325 |
| cagr | -0.4751 |
| net_avg_win | 51.9275 |
| net_avg_loss | -77.8695 |
| avg_hold_time_bars | 21.5441 |
| exposure | 0.4883 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

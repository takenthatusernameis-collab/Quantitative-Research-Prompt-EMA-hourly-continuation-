# EMA Hourly Continuation — CCD/USDT P12_200

**Symbol:** CCD/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 384 |
| net_profit_factor | 0.5597 |
| net_win_rate | 0.4349 |
| gross_profit_factor | 0.8264 |
| gross_win_rate | 0.4401 |
| sharpe_ratio | -3.4371 |
| sortino_ratio | -0.9308 |
| max_drawdown | 0.6995 |
| cagr | -0.3652 |
| net_avg_win | 51.9271 |
| net_avg_loss | -71.4010 |
| avg_hold_time_bars | 38.9479 |
| exposure | 0.6768 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

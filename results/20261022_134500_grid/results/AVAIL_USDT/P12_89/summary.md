# EMA Hourly Continuation — AVAIL/USDT P12_89

**Symbol:** AVAIL/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 459 |
| net_profit_factor | 0.3938 |
| net_win_rate | 0.3813 |
| gross_profit_factor | 0.6475 |
| gross_win_rate | 0.3965 |
| sharpe_ratio | -8.4368 |
| sortino_ratio | -3.4326 |
| max_drawdown | 0.9083 |
| cagr | -0.8202 |
| net_avg_win | 33.5900 |
| net_avg_loss | -52.5533 |
| avg_hold_time_bars | 12.8301 |
| exposure | 0.4908 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

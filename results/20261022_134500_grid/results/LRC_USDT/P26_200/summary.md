# EMA Hourly Continuation — LRC/USDT P26_200

**Symbol:** LRC/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 326 |
| net_profit_factor | 0.5328 |
| net_win_rate | 0.4233 |
| gross_profit_factor | 0.7850 |
| gross_win_rate | 0.4325 |
| sharpe_ratio | -4.8984 |
| sortino_ratio | -1.6746 |
| max_drawdown | 0.6773 |
| cagr | -0.5563 |
| net_avg_win | 55.4825 |
| net_avg_loss | -76.4415 |
| avg_hold_time_bars | 20.0031 |
| exposure | 0.5434 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

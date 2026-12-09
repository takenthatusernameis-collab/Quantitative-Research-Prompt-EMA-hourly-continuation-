# EMA Hourly Continuation — HFT/USDT P20_50

**Symbol:** HFT/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 656 |
| net_profit_factor | 0.3896 |
| net_win_rate | 0.3857 |
| gross_profit_factor | 0.6906 |
| gross_win_rate | 0.3902 |
| sharpe_ratio | -10.1840 |
| sortino_ratio | -4.9225 |
| max_drawdown | 0.9665 |
| cagr | -0.9125 |
| net_avg_win | 24.3521 |
| net_avg_loss | -39.2434 |
| avg_hold_time_bars | 4.2485 |
| exposure | 0.2303 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

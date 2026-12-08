# EMA Hourly Continuation — PNUT/USDT P20_55

**Symbol:** PNUT/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 556 |
| net_profit_factor | 0.5395 |
| net_win_rate | 0.4496 |
| gross_profit_factor | 0.9969 |
| gross_win_rate | 0.4640 |
| sharpe_ratio | -7.2734 |
| sortino_ratio | -3.2714 |
| max_drawdown | 0.8903 |
| cagr | -0.7943 |
| net_avg_win | 41.5779 |
| net_avg_loss | -62.9688 |
| avg_hold_time_bars | 5.4838 |
| exposure | 0.2520 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

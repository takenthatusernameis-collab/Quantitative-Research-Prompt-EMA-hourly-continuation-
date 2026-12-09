# EMA Hourly Continuation — HFT/USDT P34_55

**Symbol:** HFT/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 558 |
| net_profit_factor | 0.3941 |
| net_win_rate | 0.4014 |
| gross_profit_factor | 0.8127 |
| gross_win_rate | 0.4158 |
| sharpe_ratio | -9.3015 |
| sortino_ratio | -4.1781 |
| max_drawdown | 0.9444 |
| cagr | -0.8733 |
| net_avg_win | 27.3614 |
| net_avg_loss | -46.5640 |
| avg_hold_time_bars | 3.1685 |
| exposure | 0.1461 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

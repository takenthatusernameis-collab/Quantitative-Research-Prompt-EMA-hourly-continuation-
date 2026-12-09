# EMA Hourly Continuation — HFT/USDT P8_50

**Symbol:** HFT/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 740 |
| net_profit_factor | 0.4236 |
| net_win_rate | 0.3892 |
| gross_profit_factor | 0.6516 |
| gross_win_rate | 0.3932 |
| sharpe_ratio | -9.6064 |
| sortino_ratio | -4.9359 |
| max_drawdown | 0.9652 |
| cagr | -0.9082 |
| net_avg_win | 24.5715 |
| net_avg_loss | -36.9629 |
| avg_hold_time_bars | 6.9041 |
| exposure | 0.4223 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

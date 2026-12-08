# EMA Hourly Continuation — VIRTUAL/USDT P12_200

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 167 |
| net_profit_factor | 0.6267 |
| net_win_rate | 0.4671 |
| gross_profit_factor | 0.8816 |
| gross_win_rate | 0.4731 |
| sharpe_ratio | -2.4210 |
| sortino_ratio | -0.5849 |
| max_drawdown | 0.3885 |
| cagr | -0.2505 |
| net_avg_win | 70.7106 |
| net_avg_loss | -98.8850 |
| avg_hold_time_bars | 54.8383 |
| exposure | 0.7569 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

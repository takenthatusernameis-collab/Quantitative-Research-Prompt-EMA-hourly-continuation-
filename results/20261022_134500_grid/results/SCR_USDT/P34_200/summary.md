# EMA Hourly Continuation — SCR/USDT P34_200

**Symbol:** SCR/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 231 |
| net_profit_factor | 0.7903 |
| net_win_rate | 0.5195 |
| gross_profit_factor | 1.0720 |
| gross_win_rate | 0.5195 |
| sharpe_ratio | -1.4919 |
| sortino_ratio | -0.4371 |
| max_drawdown | 0.2932 |
| cagr | -0.1869 |
| net_avg_win | 77.5112 |
| net_avg_loss | -106.0340 |
| avg_hold_time_bars | 26.1255 |
| exposure | 0.5029 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — C98/USDT P20_21

**Symbol:** C98/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 650 |
| net_profit_factor | 0.1882 |
| net_win_rate | 0.3092 |
| gross_profit_factor | 0.7518 |
| gross_win_rate | 0.4277 |
| sharpe_ratio | -16.3820 |
| sortino_ratio | -8.4846 |
| max_drawdown | 0.9981 |
| cagr | -0.9896 |
| net_avg_win | 11.5099 |
| net_avg_loss | -27.3814 |
| avg_hold_time_bars | 2.3846 |
| exposure | 0.1292 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — OVR/USDT P20_200

**Symbol:** OVR/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 142 |
| net_profit_factor | 0.5147 |
| net_win_rate | 0.4296 |
| gross_profit_factor | 0.7869 |
| gross_win_rate | 0.4507 |
| sharpe_ratio | -3.1690 |
| sortino_ratio | -0.7122 |
| max_drawdown | 0.4155 |
| cagr | -0.2993 |
| net_avg_win | 67.0457 |
| net_avg_loss | -98.1015 |
| avg_hold_time_bars | 52.2746 |
| exposure | 0.6186 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

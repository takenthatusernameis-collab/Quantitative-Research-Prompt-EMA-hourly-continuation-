# EMA Hourly Continuation — MBL/USDT P26_144

**Symbol:** MBL/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 354 |
| net_profit_factor | 0.4039 |
| net_win_rate | 0.3927 |
| gross_profit_factor | 0.6905 |
| gross_win_rate | 0.4011 |
| sharpe_ratio | -7.1746 |
| sortino_ratio | -2.5708 |
| max_drawdown | 0.8262 |
| cagr | -0.7150 |
| net_avg_win | 40.1325 |
| net_avg_loss | -64.2415 |
| avg_hold_time_bars | 16.6667 |
| exposure | 0.4876 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

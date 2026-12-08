# EMA Hourly Continuation — MBL/USDT P50_144

**Symbol:** MBL/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 312 |
| net_profit_factor | 0.3683 |
| net_win_rate | 0.3878 |
| gross_profit_factor | 0.7014 |
| gross_win_rate | 0.4038 |
| sharpe_ratio | -7.3049 |
| sortino_ratio | -2.4500 |
| max_drawdown | 0.8266 |
| cagr | -0.7082 |
| net_avg_win | 39.3882 |
| net_avg_loss | -67.7556 |
| avg_hold_time_bars | 14.5353 |
| exposure | 0.3748 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

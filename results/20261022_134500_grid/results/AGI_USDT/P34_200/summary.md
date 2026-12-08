# EMA Hourly Continuation — AGI/USDT P34_200

**Symbol:** AGI/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 178 |
| net_profit_factor | 0.6851 |
| net_win_rate | 0.4831 |
| gross_profit_factor | 0.9921 |
| gross_win_rate | 0.4944 |
| sharpe_ratio | -2.0582 |
| sortino_ratio | -0.5193 |
| max_drawdown | 0.3112 |
| cagr | -0.2213 |
| net_avg_win | 73.4055 |
| net_avg_loss | -100.1527 |
| avg_hold_time_bars | 37.8371 |
| exposure | 0.5613 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

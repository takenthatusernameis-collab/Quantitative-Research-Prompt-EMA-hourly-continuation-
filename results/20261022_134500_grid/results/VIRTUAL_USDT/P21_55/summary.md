# EMA Hourly Continuation — VIRTUAL/USDT P21_55

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 538 |
| net_profit_factor | 0.4735 |
| net_win_rate | 0.4405 |
| gross_profit_factor | 0.7977 |
| gross_win_rate | 0.4535 |
| sharpe_ratio | -7.0880 |
| sortino_ratio | -3.1251 |
| max_drawdown | 0.8826 |
| cagr | -0.7816 |
| net_avg_win | 33.3115 |
| net_avg_loss | -55.3885 |
| avg_hold_time_bars | 4.8792 |
| exposure | 0.2170 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

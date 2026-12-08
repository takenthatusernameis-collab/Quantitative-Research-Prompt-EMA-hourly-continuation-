# EMA Hourly Continuation — CCD/USDT P8_34

**Symbol:** CCD/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1068 |
| net_profit_factor | 0.2989 |
| net_win_rate | 0.4101 |
| gross_profit_factor | 1.0480 |
| gross_win_rate | 0.4485 |
| sharpe_ratio | -10.1102 |
| sortino_ratio | -4.5961 |
| max_drawdown | 0.9980 |
| cagr | -0.9154 |
| net_avg_win | 9.7148 |
| net_avg_loss | -22.5959 |
| avg_hold_time_bars | 7.0084 |
| exposure | 0.3387 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

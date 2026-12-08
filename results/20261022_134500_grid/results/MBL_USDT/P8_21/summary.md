# EMA Hourly Continuation — MBL/USDT P8_21

**Symbol:** MBL/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 968 |
| net_profit_factor | 0.1984 |
| net_win_rate | 0.3202 |
| gross_profit_factor | 0.5974 |
| gross_win_rate | 0.3554 |
| sharpe_ratio | -18.7798 |
| sortino_ratio | -11.4460 |
| max_drawdown | 0.9998 |
| cagr | -0.9976 |
| net_avg_win | 7.9797 |
| net_avg_loss | -18.9534 |
| avg_hold_time_bars | 3.9153 |
| exposure | 0.3132 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

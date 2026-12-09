# EMA Hourly Continuation — DAO/USDT P34_50

**Symbol:** DAO/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 703 |
| net_profit_factor | 0.1493 |
| net_win_rate | 0.2304 |
| gross_profit_factor | 0.3387 |
| gross_win_rate | 0.2674 |
| sharpe_ratio | -18.8014 |
| sortino_ratio | -9.9634 |
| max_drawdown | 0.9993 |
| cagr | -0.9950 |
| net_avg_win | 10.8219 |
| net_avg_loss | -21.7119 |
| avg_hold_time_bars | 3.0213 |
| exposure | 0.1770 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

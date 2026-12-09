# EMA Hourly Continuation — SPA/USDT P34_100

**Symbol:** SPA/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 392 |
| net_profit_factor | 0.3915 |
| net_win_rate | 0.4005 |
| gross_profit_factor | 0.7239 |
| gross_win_rate | 0.4158 |
| sharpe_ratio | -7.4511 |
| sortino_ratio | -2.8162 |
| max_drawdown | 0.8495 |
| cagr | -0.7472 |
| net_avg_win | 34.7507 |
| net_avg_loss | -59.3012 |
| avg_hold_time_bars | 9.0816 |
| exposure | 0.2967 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

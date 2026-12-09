# EMA Hourly Continuation — HFT/USDT P89_100

**Symbol:** HFT/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 337 |
| net_profit_factor | 0.3587 |
| net_win_rate | 0.4214 |
| gross_profit_factor | 0.8747 |
| gross_win_rate | 0.4332 |
| sharpe_ratio | -7.7680 |
| sortino_ratio | -2.7450 |
| max_drawdown | 0.8532 |
| cagr | -0.7504 |
| net_avg_win | 33.5904 |
| net_avg_loss | -68.1991 |
| avg_hold_time_bars | 2.8457 |
| exposure | 0.0793 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

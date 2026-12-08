# EMA Hourly Continuation — ADX/USDT P12_34

**Symbol:** ADX/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 532 |
| net_profit_factor | 0.3171 |
| net_win_rate | 0.3947 |
| gross_profit_factor | 0.8148 |
| gross_win_rate | 0.4380 |
| sharpe_ratio | -10.7765 |
| sortino_ratio | -4.7745 |
| max_drawdown | 0.9671 |
| cagr | -0.9157 |
| net_avg_win | 21.3627 |
| net_avg_loss | -43.9384 |
| avg_hold_time_bars | 5.1654 |
| exposure | 0.2290 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

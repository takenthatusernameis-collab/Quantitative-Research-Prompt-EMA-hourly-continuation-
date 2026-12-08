# EMA Hourly Continuation — WELL/USDT P34_55

**Symbol:** WELL/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 418 |
| net_profit_factor | 0.4049 |
| net_win_rate | 0.4354 |
| gross_profit_factor | 0.8557 |
| gross_win_rate | 0.4617 |
| sharpe_ratio | -7.6984 |
| sortino_ratio | -3.0107 |
| max_drawdown | 0.8795 |
| cagr | -0.7825 |
| net_avg_win | 32.7543 |
| net_avg_loss | -62.3880 |
| avg_hold_time_bars | 4.3110 |
| exposure | 0.1502 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

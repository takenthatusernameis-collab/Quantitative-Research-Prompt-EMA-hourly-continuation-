# EMA Hourly Continuation — TOSHI/USDT P34_200

**Symbol:** TOSHI/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 233 |
| net_profit_factor | 0.6108 |
| net_win_rate | 0.4721 |
| gross_profit_factor | 0.9157 |
| gross_win_rate | 0.4807 |
| sharpe_ratio | -3.0818 |
| sortino_ratio | -0.8843 |
| max_drawdown | 0.4713 |
| cagr | -0.3485 |
| net_avg_win | 63.7174 |
| net_avg_loss | -93.2943 |
| avg_hold_time_bars | 24.4979 |
| exposure | 0.4718 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

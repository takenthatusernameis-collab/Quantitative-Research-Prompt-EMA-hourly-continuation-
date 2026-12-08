# EMA Hourly Continuation — PONKE/USDT P12_21

**Symbol:** PONKE/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 922 |
| net_profit_factor | 0.3855 |
| net_win_rate | 0.3579 |
| gross_profit_factor | 0.8091 |
| gross_win_rate | 0.3818 |
| sharpe_ratio | -14.9327 |
| sortino_ratio | -8.7008 |
| max_drawdown | 0.9976 |
| cagr | -0.9874 |
| net_avg_win | 18.9682 |
| net_avg_loss | -27.4250 |
| avg_hold_time_bars | 2.6746 |
| exposure | 0.2038 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

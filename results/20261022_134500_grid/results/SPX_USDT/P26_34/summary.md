# EMA Hourly Continuation — SPX/USDT P26_34

**Symbol:** SPX/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 612 |
| net_profit_factor | 0.3799 |
| net_win_rate | 0.4020 |
| gross_profit_factor | 0.7872 |
| gross_win_rate | 0.4232 |
| sharpe_ratio | -11.0897 |
| sortino_ratio | -5.2786 |
| max_drawdown | 0.9756 |
| cagr | -0.9320 |
| net_avg_win | 24.2991 |
| net_avg_loss | -42.9881 |
| avg_hold_time_bars | 1.9902 |
| exposure | 0.1007 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

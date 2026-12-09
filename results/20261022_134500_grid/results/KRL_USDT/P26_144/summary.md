# EMA Hourly Continuation — KRL/USDT P26_144

**Symbol:** KRL/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 140 |
| net_profit_factor | 0.2944 |
| net_win_rate | 0.4286 |
| gross_profit_factor | 0.7961 |
| gross_win_rate | 0.4571 |
| sharpe_ratio | -5.3770 |
| sortino_ratio | -1.2002 |
| max_drawdown | 0.6310 |
| cagr | -0.4991 |
| net_avg_win | 42.5631 |
| net_avg_loss | -108.4334 |
| avg_hold_time_bars | 40.5857 |
| exposure | 0.4735 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

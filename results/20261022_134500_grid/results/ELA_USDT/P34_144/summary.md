# EMA Hourly Continuation — ELA/USDT P34_144

**Symbol:** ELA/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 340 |
| net_profit_factor | 0.4794 |
| net_win_rate | 0.4118 |
| gross_profit_factor | 0.7205 |
| gross_win_rate | 0.4206 |
| sharpe_ratio | -5.3739 |
| sortino_ratio | -1.8869 |
| max_drawdown | 0.7058 |
| cagr | -0.5907 |
| net_avg_win | 46.4215 |
| net_avg_loss | -67.7856 |
| avg_hold_time_bars | 14.0794 |
| exposure | 0.3989 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

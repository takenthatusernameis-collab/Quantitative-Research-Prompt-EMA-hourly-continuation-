# EMA Hourly Continuation — ALICE/USDT P8_200

**Symbol:** ALICE/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 346 |
| net_profit_factor | 0.6953 |
| net_win_rate | 0.4855 |
| gross_profit_factor | 0.9731 |
| gross_win_rate | 0.4971 |
| sharpe_ratio | -2.7783 |
| sortino_ratio | -0.9951 |
| max_drawdown | 0.5321 |
| cagr | -0.3689 |
| net_avg_win | 63.5116 |
| net_avg_loss | -86.2166 |
| avg_hold_time_bars | 23.9075 |
| exposure | 0.6893 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

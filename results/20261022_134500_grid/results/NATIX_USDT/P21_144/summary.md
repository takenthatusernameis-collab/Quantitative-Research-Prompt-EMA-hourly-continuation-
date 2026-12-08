# EMA Hourly Continuation — NATIX/USDT P21_144

**Symbol:** NATIX/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 134 |
| net_profit_factor | 0.8280 |
| net_win_rate | 0.5149 |
| gross_profit_factor | 1.0571 |
| gross_win_rate | 0.5149 |
| sharpe_ratio | -0.8821 |
| sortino_ratio | -0.1980 |
| max_drawdown | 0.1703 |
| cagr | -0.0887 |
| net_avg_win | 83.3688 |
| net_avg_loss | -106.8864 |
| avg_hold_time_bars | 58.7164 |
| exposure | 0.6557 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

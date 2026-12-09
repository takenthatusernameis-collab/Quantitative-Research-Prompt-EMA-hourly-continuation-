# EMA Hourly Continuation — LMWR/USDT P34_144

**Symbol:** LMWR/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 360 |
| net_profit_factor | 0.4505 |
| net_win_rate | 0.4139 |
| gross_profit_factor | 0.6920 |
| gross_win_rate | 0.4306 |
| sharpe_ratio | -5.7704 |
| sortino_ratio | -2.0767 |
| max_drawdown | 0.7650 |
| cagr | -0.6326 |
| net_avg_win | 41.0608 |
| net_avg_loss | -64.3626 |
| avg_hold_time_bars | 13.7278 |
| exposure | 0.4118 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

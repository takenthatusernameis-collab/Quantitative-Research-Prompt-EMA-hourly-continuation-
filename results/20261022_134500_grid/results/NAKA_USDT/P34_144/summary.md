# EMA Hourly Continuation — NAKA/USDT P34_144

**Symbol:** NAKA/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 238 |
| net_profit_factor | 0.6696 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 1.0645 |
| gross_win_rate | 0.5168 |
| sharpe_ratio | -2.6425 |
| sortino_ratio | -0.7629 |
| max_drawdown | 0.4626 |
| cagr | -0.3162 |
| net_avg_win | 69.1184 |
| net_avg_loss | -103.2268 |
| avg_hold_time_bars | 21.0798 |
| exposure | 0.4181 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

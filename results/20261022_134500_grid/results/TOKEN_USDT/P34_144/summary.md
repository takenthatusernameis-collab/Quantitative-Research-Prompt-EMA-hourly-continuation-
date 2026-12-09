# EMA Hourly Continuation — TOKEN/USDT P34_144

**Symbol:** TOKEN/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 276 |
| net_profit_factor | 0.5376 |
| net_win_rate | 0.4493 |
| gross_profit_factor | 0.8759 |
| gross_win_rate | 0.4638 |
| sharpe_ratio | -4.4500 |
| sortino_ratio | -1.3976 |
| max_drawdown | 0.6307 |
| cagr | -0.5001 |
| net_avg_win | 57.4876 |
| net_avg_loss | -87.2381 |
| avg_hold_time_bars | 18.4493 |
| exposure | 0.4243 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — AGI/USDT P20_144

**Symbol:** AGI/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 252 |
| net_profit_factor | 0.5636 |
| net_win_rate | 0.4325 |
| gross_profit_factor | 0.7860 |
| gross_win_rate | 0.4365 |
| sharpe_ratio | -3.8353 |
| sortino_ratio | -1.1595 |
| max_drawdown | 0.5291 |
| cagr | -0.4191 |
| net_avg_win | 62.1836 |
| net_avg_loss | -84.0961 |
| avg_hold_time_bars | 25.7738 |
| exposure | 0.5413 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — NAKA/USDT P21_144

**Symbol:** NAKA/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 247 |
| net_profit_factor | 0.7134 |
| net_win_rate | 0.4899 |
| gross_profit_factor | 1.0208 |
| gross_win_rate | 0.5020 |
| sharpe_ratio | -2.3814 |
| sortino_ratio | -0.7113 |
| max_drawdown | 0.4071 |
| cagr | -0.2875 |
| net_avg_win | 76.4227 |
| net_avg_loss | -102.8665 |
| avg_hold_time_bars | 28.1296 |
| exposure | 0.5790 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

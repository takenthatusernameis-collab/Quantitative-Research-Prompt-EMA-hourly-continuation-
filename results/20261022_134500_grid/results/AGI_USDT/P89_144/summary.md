# EMA Hourly Continuation — AGI/USDT P89_144

**Symbol:** AGI/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 242 |
| net_profit_factor | 0.5625 |
| net_win_rate | 0.4793 |
| gross_profit_factor | 0.9311 |
| gross_win_rate | 0.4876 |
| sharpe_ratio | -3.4257 |
| sortino_ratio | -1.0176 |
| max_drawdown | 0.4995 |
| cagr | -0.3844 |
| net_avg_win | 53.8043 |
| net_avg_loss | -88.0625 |
| avg_hold_time_bars | 8.2645 |
| exposure | 0.1667 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — GHX/USDT P89_144

**Symbol:** GHX/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 310 |
| net_profit_factor | 0.1907 |
| net_win_rate | 0.3000 |
| gross_profit_factor | 0.4277 |
| gross_win_rate | 0.3387 |
| sharpe_ratio | -9.7533 |
| sortino_ratio | -3.3362 |
| max_drawdown | 0.9054 |
| cagr | -0.8190 |
| net_avg_win | 22.9021 |
| net_avg_loss | -51.4649 |
| avg_hold_time_bars | 5.2645 |
| exposure | 0.1360 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

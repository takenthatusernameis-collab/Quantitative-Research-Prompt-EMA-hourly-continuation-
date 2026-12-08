# EMA Hourly Continuation — GRASS/USDT P12_34

**Symbol:** GRASS/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 718 |
| net_profit_factor | 0.5828 |
| net_win_rate | 0.4875 |
| gross_profit_factor | 0.9949 |
| gross_win_rate | 0.4972 |
| sharpe_ratio | -6.0281 |
| sortino_ratio | -3.1067 |
| max_drawdown | 0.8751 |
| cagr | -0.7703 |
| net_avg_win | 34.5955 |
| net_avg_loss | -56.4539 |
| avg_hold_time_bars | 4.4680 |
| exposure | 0.2673 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

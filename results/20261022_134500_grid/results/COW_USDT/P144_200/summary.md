# EMA Hourly Continuation — COW/USDT P144_200

**Symbol:** COW/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 175 |
| net_profit_factor | 0.6327 |
| net_win_rate | 0.5143 |
| gross_profit_factor | 1.0635 |
| gross_win_rate | 0.5200 |
| sharpe_ratio | -2.3727 |
| sortino_ratio | -0.6096 |
| max_drawdown | 0.3375 |
| cagr | -0.2439 |
| net_avg_win | 61.2896 |
| net_avg_loss | -102.5752 |
| avg_hold_time_bars | 7.2057 |
| exposure | 0.1042 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — KRL/USDT P8_200

**Symbol:** KRL/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 107 |
| net_profit_factor | 0.6191 |
| net_win_rate | 0.5140 |
| gross_profit_factor | 1.1636 |
| gross_win_rate | 0.5421 |
| sharpe_ratio | -1.9034 |
| sortino_ratio | -0.3721 |
| max_drawdown | 0.2779 |
| cagr | -0.1678 |
| net_avg_win | 65.7429 |
| net_avg_loss | -112.3124 |
| avg_hold_time_bars | 92.7196 |
| exposure | 0.8267 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

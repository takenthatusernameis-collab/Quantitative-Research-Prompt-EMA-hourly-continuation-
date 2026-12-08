# EMA Hourly Continuation — SPX/USDT P8_12

**Symbol:** SPX/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1025 |
| net_profit_factor | 0.3331 |
| net_win_rate | 0.3785 |
| gross_profit_factor | 0.7017 |
| gross_win_rate | 0.3980 |
| sharpe_ratio | -16.5058 |
| sortino_ratio | -10.1246 |
| max_drawdown | 0.9994 |
| cagr | -0.9954 |
| net_avg_win | 12.8662 |
| net_avg_loss | -23.5262 |
| avg_hold_time_bars | 1.8283 |
| exposure | 0.1549 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — TOSHI/USDT P144_200

**Symbol:** TOSHI/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 227 |
| net_profit_factor | 0.4121 |
| net_win_rate | 0.4581 |
| gross_profit_factor | 0.8419 |
| gross_win_rate | 0.4802 |
| sharpe_ratio | -5.0336 |
| sortino_ratio | -1.4545 |
| max_drawdown | 0.6291 |
| cagr | -0.5075 |
| net_avg_win | 42.0647 |
| net_avg_loss | -86.2973 |
| avg_hold_time_bars | 4.4934 |
| exposure | 0.0843 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

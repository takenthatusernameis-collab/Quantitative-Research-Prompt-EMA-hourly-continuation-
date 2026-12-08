# EMA Hourly Continuation — VERONA/USDT P21_144

**Symbol:** VERONA/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 264 |
| net_profit_factor | 0.4330 |
| net_win_rate | 0.3712 |
| gross_profit_factor | 0.6264 |
| gross_win_rate | 0.3788 |
| sharpe_ratio | -5.6136 |
| sortino_ratio | -1.7333 |
| max_drawdown | 0.6791 |
| cagr | -0.5608 |
| net_avg_win | 52.6704 |
| net_avg_loss | -71.8175 |
| avg_hold_time_bars | 22.8523 |
| exposure | 0.5028 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — SPX/USDT P34_144

**Symbol:** SPX/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 311 |
| net_profit_factor | 0.5476 |
| net_win_rate | 0.4309 |
| gross_profit_factor | 0.7840 |
| gross_win_rate | 0.4309 |
| sharpe_ratio | -4.8807 |
| sortino_ratio | -1.6164 |
| max_drawdown | 0.6700 |
| cagr | -0.5519 |
| net_avg_win | 60.5302 |
| net_avg_loss | -83.6778 |
| avg_hold_time_bars | 14.7974 |
| exposure | 0.3804 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

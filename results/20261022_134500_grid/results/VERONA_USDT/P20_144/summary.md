# EMA Hourly Continuation — VERONA/USDT P20_144

**Symbol:** VERONA/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 270 |
| net_profit_factor | 0.4447 |
| net_win_rate | 0.3741 |
| gross_profit_factor | 0.6535 |
| gross_win_rate | 0.3852 |
| sharpe_ratio | -5.5517 |
| sortino_ratio | -1.7339 |
| max_drawdown | 0.6780 |
| cagr | -0.5597 |
| net_avg_win | 53.5131 |
| net_avg_loss | -71.9167 |
| avg_hold_time_bars | 22.2778 |
| exposure | 0.5012 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

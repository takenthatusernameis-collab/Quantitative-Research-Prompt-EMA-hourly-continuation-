# EMA Hourly Continuation — WELL/USDT P26_34

**Symbol:** WELL/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 483 |
| net_profit_factor | 0.3137 |
| net_win_rate | 0.3830 |
| gross_profit_factor | 0.7856 |
| gross_win_rate | 0.4431 |
| sharpe_ratio | -10.3295 |
| sortino_ratio | -4.4266 |
| max_drawdown | 0.9550 |
| cagr | -0.8932 |
| net_avg_win | 23.5490 |
| net_avg_loss | -46.6092 |
| avg_hold_time_bars | 3.9793 |
| exposure | 0.1602 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

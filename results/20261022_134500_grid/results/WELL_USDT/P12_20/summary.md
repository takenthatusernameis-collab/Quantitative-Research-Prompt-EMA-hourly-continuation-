# EMA Hourly Continuation — WELL/USDT P12_20

**Symbol:** WELL/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 680 |
| net_profit_factor | 0.3116 |
| net_win_rate | 0.3956 |
| gross_profit_factor | 0.8207 |
| gross_win_rate | 0.4368 |
| sharpe_ratio | -11.7609 |
| sortino_ratio | -5.9104 |
| max_drawdown | 0.9839 |
| cagr | -0.9508 |
| net_avg_win | 16.5543 |
| net_avg_loss | -34.7730 |
| avg_hold_time_bars | 3.7176 |
| exposure | 0.2107 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

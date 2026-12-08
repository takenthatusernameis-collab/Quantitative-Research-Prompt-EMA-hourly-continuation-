# EMA Hourly Continuation — SUPRA/USDT P26_50

**Symbol:** SUPRA/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 619 |
| net_profit_factor | 0.4849 |
| net_win_rate | 0.4055 |
| gross_profit_factor | 0.7892 |
| gross_win_rate | 0.4071 |
| sharpe_ratio | -8.9618 |
| sortino_ratio | -4.2485 |
| max_drawdown | 0.9448 |
| cagr | -0.8755 |
| net_avg_win | 35.3447 |
| net_avg_loss | -49.7147 |
| avg_hold_time_bars | 2.8029 |
| exposure | 0.1446 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

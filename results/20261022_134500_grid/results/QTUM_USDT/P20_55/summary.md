# EMA Hourly Continuation — QTUM/USDT P20_55

**Symbol:** QTUM/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 390 |
| net_profit_factor | 0.5236 |
| net_win_rate | 0.4667 |
| gross_profit_factor | 0.9815 |
| gross_win_rate | 0.4795 |
| sharpe_ratio | -5.8247 |
| sortino_ratio | -2.1919 |
| max_drawdown | 0.7750 |
| cagr | -0.6589 |
| net_avg_win | 46.5568 |
| net_avg_loss | -77.7956 |
| avg_hold_time_bars | 10.3077 |
| exposure | 0.3350 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

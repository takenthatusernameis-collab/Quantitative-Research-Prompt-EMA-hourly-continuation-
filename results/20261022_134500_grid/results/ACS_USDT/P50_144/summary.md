# EMA Hourly Continuation — ACS/USDT P50_144

**Symbol:** ACS/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 385 |
| net_profit_factor | 0.2786 |
| net_win_rate | 0.3429 |
| gross_profit_factor | 0.4716 |
| gross_win_rate | 0.3558 |
| sharpe_ratio | -9.0580 |
| sortino_ratio | -3.3781 |
| max_drawdown | 0.9025 |
| cagr | -0.8147 |
| net_avg_win | 26.4083 |
| net_avg_loss | -49.4513 |
| avg_hold_time_bars | 10.8468 |
| exposure | 0.3452 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

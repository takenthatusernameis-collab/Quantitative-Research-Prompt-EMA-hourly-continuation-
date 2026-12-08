# EMA Hourly Continuation — PORTAL/USDT P8_144

**Symbol:** PORTAL/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 343 |
| net_profit_factor | 0.5611 |
| net_win_rate | 0.4490 |
| gross_profit_factor | 0.7886 |
| gross_win_rate | 0.4490 |
| sharpe_ratio | -4.1618 |
| sortino_ratio | -1.4680 |
| max_drawdown | 0.6361 |
| cagr | -0.5020 |
| net_avg_win | 51.0726 |
| net_avg_loss | -74.1621 |
| avg_hold_time_bars | 25.2187 |
| exposure | 0.7208 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

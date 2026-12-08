# EMA Hourly Continuation — TLOS/USDT P12_144

**Symbol:** TLOS/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 193 |
| net_profit_factor | 0.6751 |
| net_win_rate | 0.5026 |
| gross_profit_factor | 1.0699 |
| gross_win_rate | 0.5233 |
| sharpe_ratio | -2.1866 |
| sortino_ratio | -0.5724 |
| max_drawdown | 0.3937 |
| cagr | -0.2474 |
| net_avg_win | 69.0692 |
| net_avg_loss | -103.3750 |
| avg_hold_time_bars | 42.2176 |
| exposure | 0.6790 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

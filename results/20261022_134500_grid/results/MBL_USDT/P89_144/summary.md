# EMA Hourly Continuation — MBL/USDT P89_144

**Symbol:** MBL/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 356 |
| net_profit_factor | 0.2766 |
| net_win_rate | 0.3511 |
| gross_profit_factor | 0.6663 |
| gross_win_rate | 0.3764 |
| sharpe_ratio | -9.7696 |
| sortino_ratio | -3.5493 |
| max_drawdown | 0.9254 |
| cagr | -0.8426 |
| net_avg_win | 28.2026 |
| net_avg_loss | -55.1824 |
| avg_hold_time_bars | 5.3539 |
| exposure | 0.1575 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

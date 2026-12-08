# EMA Hourly Continuation — CVC/USDT P21_144

**Symbol:** CVC/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 245 |
| net_profit_factor | 0.5967 |
| net_win_rate | 0.4816 |
| gross_profit_factor | 0.9142 |
| gross_win_rate | 0.4857 |
| sharpe_ratio | -3.1010 |
| sortino_ratio | -0.9222 |
| max_drawdown | 0.4735 |
| cagr | -0.3590 |
| net_avg_win | 57.1978 |
| net_avg_loss | -89.0661 |
| avg_hold_time_bars | 24.9592 |
| exposure | 0.5096 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — TLOS/USDT P55_144

**Symbol:** TLOS/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 181 |
| net_profit_factor | 0.4796 |
| net_win_rate | 0.4696 |
| gross_profit_factor | 0.9243 |
| gross_win_rate | 0.4807 |
| sharpe_ratio | -4.0708 |
| sortino_ratio | -1.0288 |
| max_drawdown | 0.5426 |
| cagr | -0.4144 |
| net_avg_win | 56.3367 |
| net_avg_loss | -104.0011 |
| avg_hold_time_bars | 14.1381 |
| exposure | 0.2132 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

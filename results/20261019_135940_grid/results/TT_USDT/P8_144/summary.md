# EMA Hourly Continuation — TT/USDT P8_144

**Symbol:** TT/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 820 |
| net_profit_factor | 0.4944 |
| net_win_rate | 0.3622 |
| gross_profit_factor | 0.7596 |
| gross_win_rate | 0.3732 |
| sharpe_ratio | -7.9243 |
| sortino_ratio | -3.1760 |
| max_drawdown | 0.9791 |
| cagr | -0.7800 |
| net_avg_win | 32.2002 |
| net_avg_loss | -36.9866 |
| avg_hold_time_bars | 18.2354 |
| exposure | 0.6766 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

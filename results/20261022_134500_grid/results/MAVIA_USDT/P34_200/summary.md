# EMA Hourly Continuation — MAVIA/USDT P34_200

**Symbol:** MAVIA/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 237 |
| net_profit_factor | 0.6920 |
| net_win_rate | 0.4852 |
| gross_profit_factor | 0.9396 |
| gross_win_rate | 0.4852 |
| sharpe_ratio | -2.4103 |
| sortino_ratio | -0.7135 |
| max_drawdown | 0.3988 |
| cagr | -0.2847 |
| net_avg_win | 71.9036 |
| net_avg_loss | -97.9498 |
| avg_hold_time_bars | 27.6245 |
| exposure | 0.5456 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

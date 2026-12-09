# EMA Hourly Continuation — KRL/USDT P21_89

**Symbol:** KRL/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 226 |
| net_profit_factor | 0.2494 |
| net_win_rate | 0.3761 |
| gross_profit_factor | 0.8583 |
| gross_win_rate | 0.4558 |
| sharpe_ratio | -7.8807 |
| sortino_ratio | -2.3085 |
| max_drawdown | 0.8177 |
| cagr | -0.7097 |
| net_avg_win | 31.9044 |
| net_avg_loss | -77.1203 |
| avg_hold_time_bars | 19.0177 |
| exposure | 0.3582 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

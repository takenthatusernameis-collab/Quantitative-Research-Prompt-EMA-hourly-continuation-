# EMA Hourly Continuation — ADX/USDT P8_34

**Symbol:** ADX/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 575 |
| net_profit_factor | 0.3176 |
| net_win_rate | 0.3930 |
| gross_profit_factor | 0.6803 |
| gross_win_rate | 0.4191 |
| sharpe_ratio | -10.8145 |
| sortino_ratio | -4.9412 |
| max_drawdown | 0.9714 |
| cagr | -0.9230 |
| net_avg_win | 19.9762 |
| net_avg_loss | -40.7340 |
| avg_hold_time_bars | 6.7565 |
| exposure | 0.3237 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

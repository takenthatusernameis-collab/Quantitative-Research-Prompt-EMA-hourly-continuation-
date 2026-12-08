# EMA Hourly Continuation — LRC/USDT P8_89

**Symbol:** LRC/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 548 |
| net_profit_factor | 0.4382 |
| net_win_rate | 0.4015 |
| gross_profit_factor | 0.6954 |
| gross_win_rate | 0.4124 |
| sharpe_ratio | -7.9661 |
| sortino_ratio | -3.5156 |
| max_drawdown | 0.9107 |
| cagr | -0.8253 |
| net_avg_win | 32.2065 |
| net_avg_loss | -49.2946 |
| avg_hold_time_bars | 12.7135 |
| exposure | 0.5806 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

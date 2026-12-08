# EMA Hourly Continuation — GHX/USDT P21_89

**Symbol:** GHX/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 447 |
| net_profit_factor | 0.2943 |
| net_win_rate | 0.3736 |
| gross_profit_factor | 0.5461 |
| gross_win_rate | 0.3826 |
| sharpe_ratio | -9.0283 |
| sortino_ratio | -3.6355 |
| max_drawdown | 0.9195 |
| cagr | -0.8387 |
| net_avg_win | 22.9176 |
| net_avg_loss | -46.4475 |
| avg_hold_time_bars | 8.4273 |
| exposure | 0.3139 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

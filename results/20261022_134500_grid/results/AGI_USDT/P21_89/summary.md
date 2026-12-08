# EMA Hourly Continuation — AGI/USDT P21_89

**Symbol:** AGI/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 328 |
| net_profit_factor | 0.5701 |
| net_win_rate | 0.4421 |
| gross_profit_factor | 0.8434 |
| gross_win_rate | 0.4543 |
| sharpe_ratio | -4.2164 |
| sortino_ratio | -1.4655 |
| max_drawdown | 0.6139 |
| cagr | -0.4929 |
| net_avg_win | 55.3668 |
| net_avg_loss | -76.9547 |
| avg_hold_time_bars | 16.0793 |
| exposure | 0.4395 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

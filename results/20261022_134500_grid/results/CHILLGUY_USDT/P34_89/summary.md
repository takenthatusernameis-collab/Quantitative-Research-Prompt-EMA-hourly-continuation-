# EMA Hourly Continuation — CHILLGUY/USDT P34_89

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 389 |
| net_profit_factor | 0.6178 |
| net_win_rate | 0.4730 |
| gross_profit_factor | 0.9170 |
| gross_win_rate | 0.4807 |
| sharpe_ratio | -3.9878 |
| sortino_ratio | -1.5078 |
| max_drawdown | 0.6370 |
| cagr | -0.5055 |
| net_avg_win | 54.3665 |
| net_avg_loss | -78.9844 |
| avg_hold_time_bars | 7.5193 |
| exposure | 0.2437 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

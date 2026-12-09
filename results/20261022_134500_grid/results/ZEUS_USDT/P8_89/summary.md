# EMA Hourly Continuation — ZEUS/USDT P8_89

**Symbol:** ZEUS/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 642 |
| net_profit_factor | 0.5064 |
| net_win_rate | 0.3598 |
| gross_profit_factor | 0.6966 |
| gross_win_rate | 0.3645 |
| sharpe_ratio | -9.6241 |
| sortino_ratio | -4.6199 |
| max_drawdown | 0.9556 |
| cagr | -0.8909 |
| net_avg_win | 42.2802 |
| net_avg_loss | -46.9248 |
| avg_hold_time_bars | 11.2352 |
| exposure | 0.6011 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

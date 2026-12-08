# EMA Hourly Continuation — CVC/USDT P55_89

**Symbol:** CVC/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 275 |
| net_profit_factor | 0.4943 |
| net_win_rate | 0.4764 |
| gross_profit_factor | 0.9772 |
| gross_win_rate | 0.4909 |
| sharpe_ratio | -4.9077 |
| sortino_ratio | -1.5703 |
| max_drawdown | 0.6578 |
| cagr | -0.5315 |
| net_avg_win | 48.2001 |
| net_avg_loss | -88.7126 |
| avg_hold_time_bars | 7.6400 |
| exposure | 0.1751 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — COQ/USDT P55_89

**Symbol:** COQ/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 433 |
| net_profit_factor | 0.3761 |
| net_win_rate | 0.3187 |
| gross_profit_factor | 0.6121 |
| gross_win_rate | 0.3187 |
| sharpe_ratio | -10.2645 |
| sortino_ratio | -4.1262 |
| max_drawdown | 0.9378 |
| cagr | -0.8659 |
| net_avg_win | 40.9031 |
| net_avg_loss | -50.8703 |
| avg_hold_time_bars | 3.0762 |
| exposure | 0.1110 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

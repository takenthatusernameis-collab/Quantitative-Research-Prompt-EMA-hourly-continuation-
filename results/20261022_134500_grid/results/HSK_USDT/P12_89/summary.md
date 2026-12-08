# EMA Hourly Continuation — HSK/USDT P12_89

**Symbol:** HSK/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 337 |
| net_profit_factor | 0.4575 |
| net_win_rate | 0.4303 |
| gross_profit_factor | 0.7857 |
| gross_win_rate | 0.4570 |
| sharpe_ratio | -5.7999 |
| sortino_ratio | -1.9990 |
| max_drawdown | 0.7521 |
| cagr | -0.6309 |
| net_avg_win | 43.4767 |
| net_avg_loss | -71.7670 |
| avg_hold_time_bars | 19.3976 |
| exposure | 0.5404 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

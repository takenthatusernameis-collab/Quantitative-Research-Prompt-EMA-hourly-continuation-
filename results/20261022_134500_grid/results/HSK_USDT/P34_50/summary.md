# EMA Hourly Continuation — HSK/USDT P34_50

**Symbol:** HSK/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 409 |
| net_profit_factor | 0.2757 |
| net_win_rate | 0.3447 |
| gross_profit_factor | 0.7392 |
| gross_win_rate | 0.4230 |
| sharpe_ratio | -11.5278 |
| sortino_ratio | -4.5688 |
| max_drawdown | 0.9706 |
| cagr | -0.9190 |
| net_avg_win | 26.1592 |
| net_avg_loss | -49.9157 |
| avg_hold_time_bars | 4.9071 |
| exposure | 0.1659 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

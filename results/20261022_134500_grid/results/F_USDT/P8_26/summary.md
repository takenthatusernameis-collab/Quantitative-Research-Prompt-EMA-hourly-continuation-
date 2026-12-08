# EMA Hourly Continuation — F/USDT P8_26

**Symbol:** F/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 805 |
| net_profit_factor | 0.4763 |
| net_win_rate | 0.4584 |
| gross_profit_factor | 0.9176 |
| gross_win_rate | 0.4795 |
| sharpe_ratio | -9.6075 |
| sortino_ratio | -5.1446 |
| max_drawdown | 0.9749 |
| cagr | -0.9280 |
| net_avg_win | 23.9781 |
| net_avg_loss | -42.6049 |
| avg_hold_time_bars | 4.7814 |
| exposure | 0.3207 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

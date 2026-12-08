# EMA Hourly Continuation — HSK/USDT P20_34

**Symbol:** HSK/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 493 |
| net_profit_factor | 0.2834 |
| net_win_rate | 0.3489 |
| gross_profit_factor | 0.7494 |
| gross_win_rate | 0.4057 |
| sharpe_ratio | -12.9482 |
| sortino_ratio | -5.6668 |
| max_drawdown | 0.9868 |
| cagr | -0.9546 |
| net_avg_win | 22.6724 |
| net_avg_loss | -42.8654 |
| avg_hold_time_bars | 5.3753 |
| exposure | 0.2191 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

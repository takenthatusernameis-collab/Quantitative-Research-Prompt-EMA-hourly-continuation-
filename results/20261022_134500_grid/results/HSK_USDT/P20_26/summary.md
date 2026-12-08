# EMA Hourly Continuation — HSK/USDT P20_26

**Symbol:** HSK/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 515 |
| net_profit_factor | 0.2300 |
| net_win_rate | 0.3126 |
| gross_profit_factor | 0.7903 |
| gross_win_rate | 0.4039 |
| sharpe_ratio | -14.8997 |
| sortino_ratio | -6.8444 |
| max_drawdown | 0.9954 |
| cagr | -0.9794 |
| net_avg_win | 18.4659 |
| net_avg_loss | -36.5138 |
| avg_hold_time_bars | 4.3612 |
| exposure | 0.1857 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

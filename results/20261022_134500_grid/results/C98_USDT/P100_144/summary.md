# EMA Hourly Continuation — C98/USDT P100_144

**Symbol:** C98/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 276 |
| net_profit_factor | 0.5154 |
| net_win_rate | 0.4928 |
| gross_profit_factor | 0.9772 |
| gross_win_rate | 0.5072 |
| sharpe_ratio | -4.0122 |
| sortino_ratio | -1.2724 |
| max_drawdown | 0.5887 |
| cagr | -0.4564 |
| net_avg_win | 44.2714 |
| net_avg_loss | -83.4445 |
| avg_hold_time_bars | 4.2572 |
| exposure | 0.0979 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

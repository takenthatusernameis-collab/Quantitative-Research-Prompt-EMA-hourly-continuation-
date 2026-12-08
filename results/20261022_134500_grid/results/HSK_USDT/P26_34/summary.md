# EMA Hourly Continuation — HSK/USDT P26_34

**Symbol:** HSK/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 461 |
| net_profit_factor | 0.2520 |
| net_win_rate | 0.3189 |
| gross_profit_factor | 0.7396 |
| gross_win_rate | 0.3970 |
| sharpe_ratio | -14.0711 |
| sortino_ratio | -6.1219 |
| max_drawdown | 0.9920 |
| cagr | -0.9686 |
| net_avg_win | 22.7278 |
| net_avg_loss | -42.2191 |
| avg_hold_time_bars | 4.9176 |
| exposure | 0.1874 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

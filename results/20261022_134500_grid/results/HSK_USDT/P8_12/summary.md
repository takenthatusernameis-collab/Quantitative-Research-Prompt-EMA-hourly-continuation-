# EMA Hourly Continuation — HSK/USDT P8_12

**Symbol:** HSK/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 711 |
| net_profit_factor | 0.1577 |
| net_win_rate | 0.2658 |
| gross_profit_factor | 0.5781 |
| gross_win_rate | 0.3783 |
| sharpe_ratio | -19.5178 |
| sortino_ratio | -10.8496 |
| max_drawdown | 0.9998 |
| cagr | -0.9977 |
| net_avg_win | 9.9057 |
| net_avg_loss | -22.7393 |
| avg_hold_time_bars | 4.0788 |
| exposure | 0.2397 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

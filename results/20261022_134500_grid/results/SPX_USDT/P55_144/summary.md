# EMA Hourly Continuation — SPX/USDT P55_144

**Symbol:** SPX/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 304 |
| net_profit_factor | 0.5853 |
| net_win_rate | 0.4539 |
| gross_profit_factor | 0.8933 |
| gross_win_rate | 0.4638 |
| sharpe_ratio | -4.2541 |
| sortino_ratio | -1.4066 |
| max_drawdown | 0.6264 |
| cagr | -0.4943 |
| net_avg_win | 62.3785 |
| net_avg_loss | -88.6058 |
| avg_hold_time_bars | 9.7072 |
| exposure | 0.2439 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

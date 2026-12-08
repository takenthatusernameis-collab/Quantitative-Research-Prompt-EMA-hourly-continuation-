# EMA Hourly Continuation — HSK/USDT P55_144

**Symbol:** HSK/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 241 |
| net_profit_factor | 0.3676 |
| net_win_rate | 0.4025 |
| gross_profit_factor | 0.7767 |
| gross_win_rate | 0.4357 |
| sharpe_ratio | -6.5155 |
| sortino_ratio | -1.9158 |
| max_drawdown | 0.7559 |
| cagr | -0.6326 |
| net_avg_win | 44.8861 |
| net_avg_loss | -82.2559 |
| avg_hold_time_bars | 12.1660 |
| exposure | 0.2424 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

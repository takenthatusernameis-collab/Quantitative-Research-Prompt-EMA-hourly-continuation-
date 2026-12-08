# EMA Hourly Continuation — HSK/USDT P12_144

**Symbol:** HSK/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 278 |
| net_profit_factor | 0.3979 |
| net_win_rate | 0.4029 |
| gross_profit_factor | 0.6939 |
| gross_win_rate | 0.4317 |
| sharpe_ratio | -5.8634 |
| sortino_ratio | -1.8408 |
| max_drawdown | 0.7212 |
| cagr | -0.6000 |
| net_avg_win | 42.3456 |
| net_avg_loss | -71.8118 |
| avg_hold_time_bars | 26.8885 |
| exposure | 0.6179 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

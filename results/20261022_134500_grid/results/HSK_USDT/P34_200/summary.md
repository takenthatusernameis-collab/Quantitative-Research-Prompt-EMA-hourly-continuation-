# EMA Hourly Continuation — HSK/USDT P34_200

**Symbol:** HSK/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 230 |
| net_profit_factor | 0.4401 |
| net_win_rate | 0.4087 |
| gross_profit_factor | 0.7308 |
| gross_win_rate | 0.4304 |
| sharpe_ratio | -5.0767 |
| sortino_ratio | -1.4437 |
| max_drawdown | 0.6348 |
| cagr | -0.5110 |
| net_avg_win | 52.4851 |
| net_avg_loss | -82.4222 |
| avg_hold_time_bars | 24.3391 |
| exposure | 0.4628 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

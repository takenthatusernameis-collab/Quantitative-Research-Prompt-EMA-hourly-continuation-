# EMA Hourly Continuation — SD/USDT P8_26

**Symbol:** SD/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 739 |
| net_profit_factor | 0.3264 |
| net_win_rate | 0.3789 |
| gross_profit_factor | 0.6213 |
| gross_win_rate | 0.3951 |
| sharpe_ratio | -11.8587 |
| sortino_ratio | -6.1118 |
| max_drawdown | 0.9856 |
| cagr | -0.9535 |
| net_avg_win | 17.0543 |
| net_avg_loss | -31.8752 |
| avg_hold_time_bars | 5.1894 |
| exposure | 0.3170 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — HSK/USDT P12_26

**Symbol:** HSK/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 557 |
| net_profit_factor | 0.3071 |
| net_win_rate | 0.3716 |
| gross_profit_factor | 0.8098 |
| gross_win_rate | 0.4273 |
| sharpe_ratio | -12.5418 |
| sortino_ratio | -5.7251 |
| max_drawdown | 0.9866 |
| cagr | -0.9554 |
| net_avg_win | 21.1185 |
| net_avg_loss | -40.6717 |
| avg_hold_time_bars | 6.0162 |
| exposure | 0.2770 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

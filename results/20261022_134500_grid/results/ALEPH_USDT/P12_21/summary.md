# EMA Hourly Continuation — ALEPH/USDT P12_21

**Symbol:** ALEPH/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 570 |
| net_profit_factor | 0.2644 |
| net_win_rate | 0.3719 |
| gross_profit_factor | 0.6874 |
| gross_win_rate | 0.4298 |
| sharpe_ratio | -12.1117 |
| sortino_ratio | -5.5837 |
| max_drawdown | 0.9831 |
| cagr | -0.9490 |
| net_avg_win | 16.6640 |
| net_avg_loss | -37.3265 |
| avg_hold_time_bars | 3.8316 |
| exposure | 0.1820 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

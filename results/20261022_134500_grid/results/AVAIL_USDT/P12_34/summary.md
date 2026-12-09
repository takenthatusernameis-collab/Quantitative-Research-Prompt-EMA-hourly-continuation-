# EMA Hourly Continuation — AVAIL/USDT P12_34

**Symbol:** AVAIL/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 680 |
| net_profit_factor | 0.2989 |
| net_win_rate | 0.3676 |
| gross_profit_factor | 0.7212 |
| gross_win_rate | 0.4074 |
| sharpe_ratio | -12.9118 |
| sortino_ratio | -6.4912 |
| max_drawdown | 0.9898 |
| cagr | -0.9649 |
| net_avg_win | 16.8794 |
| net_avg_loss | -32.8326 |
| avg_hold_time_bars | 4.7882 |
| exposure | 0.2713 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

# EMA Hourly Continuation — PNUT/USDT P12_26

**Symbol:** PNUT/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 783 |
| net_profit_factor | 0.4238 |
| net_win_rate | 0.4227 |
| gross_profit_factor | 0.8875 |
| gross_win_rate | 0.4483 |
| sharpe_ratio | -11.2393 |
| sortino_ratio | -5.9886 |
| max_drawdown | 0.9850 |
| cagr | -0.9512 |
| net_avg_win | 21.8803 |
| net_avg_loss | -37.8051 |
| avg_hold_time_bars | 3.0766 |
| exposure | 0.1991 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

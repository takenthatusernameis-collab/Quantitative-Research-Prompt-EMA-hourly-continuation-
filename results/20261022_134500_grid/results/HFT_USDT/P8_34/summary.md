# EMA Hourly Continuation — HFT/USDT P8_34

**Symbol:** HFT/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 852 |
| net_profit_factor | 0.4229 |
| net_win_rate | 0.3873 |
| gross_profit_factor | 0.7188 |
| gross_win_rate | 0.3991 |
| sharpe_ratio | -11.1424 |
| sortino_ratio | -6.1447 |
| max_drawdown | 0.9852 |
| cagr | -0.9512 |
| net_avg_win | 21.8609 |
| net_avg_loss | -32.6810 |
| avg_hold_time_bars | 4.8122 |
| exposure | 0.3389 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

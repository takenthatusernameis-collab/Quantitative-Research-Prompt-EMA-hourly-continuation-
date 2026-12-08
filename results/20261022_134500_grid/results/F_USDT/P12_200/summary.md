# EMA Hourly Continuation — F/USDT P12_200

**Symbol:** F/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 263 |
| net_profit_factor | 0.7553 |
| net_win_rate | 0.4981 |
| gross_profit_factor | 1.0188 |
| gross_win_rate | 0.5019 |
| sharpe_ratio | -1.9943 |
| sortino_ratio | -0.6224 |
| max_drawdown | 0.3772 |
| cagr | -0.2530 |
| net_avg_win | 77.6365 |
| net_avg_loss | -102.0047 |
| avg_hold_time_bars | 31.5513 |
| exposure | 0.6915 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.

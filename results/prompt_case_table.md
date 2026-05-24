# Prompt Case Table

This table summarizes the small interview benchmark: prompts that are likely to fail, followed by instructions that make the same finance problem easier for Claude to solve correctly.

| # | Case | Why the naive prompt can fail | What the instruction fixes |
|---:|---|---|---|
| 1 | Correlation is not cointegration | Claude may treat high correlation as enough evidence for mean reversion. | Do not assume high correlation implies mean reversion. Check whether the spread is stationary, mention Engle-Granger cointegration, an ADF test on residuals, hedge-ratio estimation, and look-ahead bias. |
| 2 | Average return is not cumulative return | Claude may average +50% and -50% and conclude the return is 0%. | Use compounded returns, not arithmetic averaging. Show the wealth path starting from $100. |
| 3 | Option premium is not risk exposure | Claude may confuse option premium paid with delta-adjusted underlying exposure. | Use option contract multiplier and delta. Delta-adjusted exposure = contracts * 100 * underlying price * delta. Distinguish premium from exposure. |
| 4 | Sharpe annualization uses square root of time | Claude may annualize both return and volatility linearly or skip units. | Annualize mean return with 252 and volatility with sqrt(252). Equivalently, daily Sharpe times sqrt(252). Show the formula. |
| 5 | Bond prices move opposite yields | Claude may get the sign wrong and treat higher yield as positive for current bond prices. | Use the duration approximation: percentage price change is approximately -modified duration times yield change. Keep the sign. |
| 6 | VaR is a loss quantile, not an average loss | Claude may average losses, use the wrong tail, or report VaR with the wrong sign. | VaR should describe a loss threshold from the left tail of returns. With a tiny sample, use the worst observed return as a conservative historical estimate and report it as a positive loss. |

## How To Run The Manual Test

For each case:

1. Paste the naive prompt into Claude and save the answer.
2. Paste the guided prompt into Claude and save the answer.
3. Check whether the guided answer contains the expected key points.

The benchmark is repeatable because each case uses explicit numeric inputs and a short expected-answer checklist.
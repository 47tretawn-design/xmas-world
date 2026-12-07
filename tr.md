---
title: "Build Your Trading Playbook with Claude"
subtitle: "How to Use AI to Research, Design, Test and Run a Rules-Based Trading System — Without Losing Your Shirt"
author: "Xmas-world Books"
lang: en-GB
---

# Before You Start

This book shows you how to use an AI assistant, specifically Claude by Anthropic, to build a **trading book**: a written, rules-based plan for how you trade, plus the simple software that tests it and (if you choose) runs it.

It is written for beginners who can use a computer but have never coded, and for experienced traders who want to work faster.

**Important — please read.** This book is education, not financial advice. Nothing in it tells you what to buy or sell. Trading shares, currencies, crypto, CFDs and options is risky: most retail traders lose money, and with leveraged products like CFDs you can lose more than you put in. Past results, backtests and AI outputs do not guarantee future returns. Only trade money you can afford to lose, check the rules and tax position where you live, and speak to a regulated financial adviser if you're unsure. Claude can be wrong, can make up numbers, and does not know live prices unless you give them to it — always check its work.

# Chapter 1: What a Trading Book Is (and Why AI Helps)

A trading book is your rulebook. It answers five questions before money is ever at risk:

1. **What do I trade?** (e.g. large UK and US shares, one currency pair, one index)
2. **When do I enter?** (the exact signal)
3. **When do I exit?** (profit target, stop-loss, time limit)
4. **How much do I risk?** (position size per trade, maximum per day)
5. **How do I review?** (a journal and a monthly check)

Most people who lose money trade on feelings, tips and headlines. A written book removes most of that.

Claude helps in four ways:

- **Thinking partner:** it asks the awkward questions you'd skip and spots holes in your rules.
- **Coder:** it writes the Python to download data, test your rules and report results — even if you've never coded.
- **Explainer:** it explains indicators, statistics and jargon in plain English.
- **Reviewer:** it reads your trade journal and points out patterns ("you lose most on Fridays", "you move your stop-loss").

What Claude does **not** do: predict the market, guarantee profits, or know today's prices unless connected to a data source.

# Chapter 2: Setting Up Your Workspace

You need:

- **Claude** (the Claude app on web, desktop or phone). For coding work, Claude Code or the desktop app can create and run files for you.
- **A free data source.** Popular choices include Yahoo Finance data (via the `yfinance` Python library), Alpha Vantage, or your broker's own data.
- **A paper-trading account.** Many brokers offer a demo or paper account with fake money. Some offer an API so software can place paper trades. Always start here.
- **A notebook or spreadsheet** for your journal.

## Your first prompt

Copy this into Claude:

> I'm a beginner. Help me write a one-page trading book. Ask me questions one at a time about what I want to trade, how much time I have, how much I could afford to lose, and my goals. Don't recommend specific investments. At the end, write the book as a checklist.

Answer honestly. Claude will turn your answers into a first draft.

# Chapter 3: Choosing a Strategy Type

There are a few broad families. Ask Claude to explain each with examples before you choose.

| Strategy type | Idea in one line | Suits |
|---|---|---|
| Trend following | Buy what's rising, sell what's falling, ride the move | Patient people, fewer trades |
| Mean reversion | Prices that stretch too far tend to snap back | Short holding periods, strict stops |
| Breakout | Enter when price leaves a range | Volatile markets |
| Momentum ranking | Hold the strongest performers, rotate monthly | Long-term, low effort |
| Long-term investing | Buy diversified funds and hold | Most people, least stress |

A useful prompt:

> Explain trend following, mean reversion and momentum ranking to a beginner. For each, give the typical win rate, holding period, biggest risk, and what kind of person it suits. Be honest about the downsides.

**Tip:** simple beats clever. A rule you can explain in two sentences is easier to test and harder to fool yourself with.

# Chapter 4: Writing Your Rules Precisely

Vague rules can't be tested. "Buy when it looks strong" is not a rule. "Buy at the next day's open when the 50-day average crosses above the 200-day average" is.

Ask Claude:

> Here are my trading rules: [paste]. Rewrite them so a computer could follow them with no judgement. Flag anything vague, and ask me to decide each unclear point.

Your rules should cover:

- **Universe:** exactly which markets (e.g. "the 100 largest UK shares").
- **Entry signal** and the price you assume you get (next open is more realistic than today's close).
- **Exit:** stop-loss, target, trailing stop or time exit.
- **Position size:** e.g. risk 1% of the account per trade.
- **Costs:** commission, spread and slippage.
- **Limits:** maximum open trades, maximum daily loss, "stop trading for the week after X losses".

# Chapter 5: Risk Management — The Part That Keeps You in the Game

More accounts die from bad risk control than bad signals.

## The 1% rule

Many traders risk no more than 1–2% of their account on any single trade. If your account is £5,000 and you risk 1%, the most you lose on one trade is £50.

**Position size = (account × risk %) ÷ (entry price − stop price)**

Ask Claude to build you a calculator:

> Write a simple spreadsheet formula (and a Python function) that works out how many shares to buy given account size, risk percent, entry price and stop price. Explain each step.

## Other guard rails

- A **maximum daily loss** (e.g. 3%) after which you stop for the day.
- A **maximum drawdown** (e.g. 15%) after which you stop and review everything.
- **No leverage** until you've traded profitably on paper for months.
- **Diversify:** don't put the whole account in one share or one sector.

# Chapter 6: Backtesting with Claude

A backtest runs your rules over past data to see what *would* have happened. It's not proof — but a strategy that fails in a backtest almost always fails live.

## Getting Claude to write the backtest

> Write a Python script using pandas and yfinance that backtests this strategy: [paste rules]. Use daily data from 2010 to today for [tickers]. Enter at the next day's open, include 0.1% costs per trade, and report: total return, annual return, maximum drawdown, win rate, number of trades, and a chart of the equity curve versus simply buying and holding. Add comments so a beginner can follow it.

Run the script (Claude Code or the desktop app can run it for you), then paste the results back:

> Here are my results. Explain them in plain English. What looks too good to be true? What could be wrong with the test?

## The traps that fool everyone

- **Overfitting:** tweaking settings until the past looks perfect. Fix: keep rules simple, test on data you didn't use to design them (out-of-sample), and be suspicious of anything that only works with one exact setting.
- **Look-ahead bias:** using information you wouldn't have had at the time (e.g. trading at today's close on a signal calculated from today's close).
- **Survivorship bias:** testing only on companies that still exist today, ignoring ones that went bust.
- **Ignoring costs:** small strategies with lots of trades often vanish once spreads and fees are included.
- **Too few trades:** 20 trades proves nothing. Aim for hundreds across different market conditions.

Ask Claude directly:

> Check my backtest code for look-ahead bias, survivorship bias and missing costs. List every problem you find and fix them.

# Chapter 7: Walk-Forward and Stress Testing

Once a strategy passes a basic backtest:

1. **Split the data.** Design on 2010–2018, then test untouched on 2019–today.
2. **Walk forward.** Re-test in rolling windows to see if it works in different periods.
3. **Stress test.** How did it do in crashes such as 2008, March 2020 and 2022? What if costs double?
4. **Monte Carlo.** Shuffle the order of trades thousands of times to see the range of possible drawdowns.

Prompt:

> Add walk-forward testing and a Monte Carlo simulation of 1,000 shuffled trade sequences to this backtest. Report the worst 5% drawdown.

# Chapter 8: Paper Trading

Paper trading uses fake money in real time. It catches problems a backtest can't: slippage, missed signals, your own nerves.

- Run your rules on paper for **at least 3 months** (longer for slow strategies).
- Log every trade in your journal: date, signal, entry, exit, result, and how you felt.
- Compare paper results with the backtest. Big gaps mean something is wrong.

If your broker has a paper-trading API, Claude can help you write a small program that checks the signal each day and places paper orders. Keep it simple, log everything, and add a "kill switch" that stops all trading if something unexpected happens.

> Write a small Python program that, once a day, checks my strategy's signals and places paper orders through [broker]'s paper API. Include logging, a maximum-loss kill switch, and a dry-run mode that only prints what it would do. Never use real-money credentials.

**Security:** never paste passwords or API keys into a chat. Keep keys in a separate, private settings file and never share it.

# Chapter 9: Going Live (Carefully)

Only consider real money when:

- Paper results roughly match the backtest over several months.
- You've followed your rules without overriding them.
- You understand every line of your book and every number in your results.

Then start **small** — a fraction of what you plan to trade eventually — and scale up slowly only if live results stay in line. Many people keep a human check on every order for the first months rather than letting software trade fully on its own.

# Chapter 10: Your Trading Journal and Monthly Review

Your journal is where improvement comes from. Each month, paste your journal (remove account numbers and personal details) into Claude:

> Here is my trading journal for November. Compare it with my rules. Where did I break them? Which setups made and lost money? What patterns do you see in my behaviour? Suggest one rule change to test on paper — not to apply live yet.

Review questions:

- Did I follow my rules on every trade?
- Is my win rate and average win/loss in line with the backtest?
- Is my drawdown within my limits?
- Am I trading more than planned (boredom, revenge trading)?

# Chapter 11: Useful Prompts Library

**Explaining**

- "Explain [indicator] like I'm new to trading, with a worked example and its main weakness."
- "What's the difference between a stop-loss and a trailing stop? When does each fail?"

**Designing**

- "Play devil's advocate against my strategy. Give me the five strongest reasons it might fail."
- "Turn my rules into a flowchart."

**Coding**

- "Write a backtest for these rules, include costs, and avoid look-ahead bias."
- "Add a chart comparing my strategy with buy-and-hold."
- "Explain this error message and fix the code."

**Reviewing**

- "Analyse this journal and tell me where I broke my own rules."
- "Is this backtest result realistic? What would a sceptical professional say?"

# Chapter 12: Honest Truths About AI and Trading

- **AI is a tool, not an oracle.** It can't see the future, and markets adapt.
- **It can be confidently wrong.** Check numbers, run the code yourself, and verify facts.
- **Edges are small and fragile.** If a strategy looks amazing, the test is probably wrong.
- **For most people, a low-cost diversified fund held for years beats active trading.** A trading book is still worth writing — even if its conclusion is "I'll invest passively and trade a small slice for learning".
- **Protect your mental health.** If trading is causing stress, sleepless nights or debt, stop and talk to someone. In the UK, free debt help is available from MoneyHelper and StepChange, and GamCare supports people who feel trading has become like gambling.

# Chapter 13: The Indicator Encyclopaedia

Indicators are formulas applied to price and volume. None of them predicts the future on its own. Each one simply describes what price has done, in a different way. Use one or two that fit your strategy, not twenty. For any indicator below you can ask Claude: *"Explain [indicator] with a worked example, show me the Python to calculate it, and tell me when it gives false signals."*

## Trend indicators

| Indicator | What it shows | Common use | Main weakness |
|---|---|---|---|
| Simple Moving Average (SMA) | Average closing price over N days | 50/200-day "golden cross" and "death cross" | Lags; whipsaws in sideways markets |
| Exponential Moving Average (EMA) | Average that weights recent prices more | Faster trend signals (e.g. 12/26 EMA) | More false signals than SMA |
| MACD | Gap between two EMAs plus a signal line | Crossovers and momentum shifts | Lags; poor in ranges |
| ADX | Trend strength (not direction), 0–100 | Above ~25 = trending; filter for trend systems | Doesn't tell you direction |
| Parabolic SAR | Dots that trail price | Trailing stops | Constant flipping in ranges |
| Ichimoku Cloud | Trend, support/resistance and momentum in one chart | All-in-one trend view | Busy; hard for beginners |
| Supertrend | ATR-based trend line | Simple trend filter and trailing stop | Lags at turning points |

## Momentum and oscillators

| Indicator | What it shows | Common use | Main weakness |
|---|---|---|---|
| RSI (Relative Strength Index) | Speed of recent gains vs losses, 0–100 | Above 70 "overbought", below 30 "oversold"; divergences | Can stay "overbought" for months in strong trends |
| Stochastic Oscillator | Close relative to recent range | Short-term turning points | Very noisy |
| CCI (Commodity Channel Index) | Distance from the average | Extremes and cycles | Noisy |
| Rate of Change / Momentum | % change over N days | Momentum ranking (strongest 12-month performers) | Sharp reversals ("momentum crashes") |
| Williams %R | Like Stochastic, inverted | Short-term entries | Noisy |

## Volatility

| Indicator | What it shows | Common use | Main weakness |
|---|---|---|---|
| ATR (Average True Range) | Average daily movement | Setting stop distance and position size | No direction |
| Bollinger Bands | Moving average ± 2 standard deviations | Squeezes before breakouts; mean reversion at the bands | Price can "walk the band" in trends |
| Keltner Channels | EMA ± ATR multiple | Breakouts, squeeze setups with Bollinger | Lag |
| Donchian Channels | Highest high / lowest low over N days | Breakout entries (Turtle Traders used 20 and 55 days) | Many false breakouts |
| VIX | Expected volatility of the S&P 500 | Market fear gauge | Not tradable directly by most beginners |

## Volume

| Indicator | What it shows | Common use | Main weakness |
|---|---|---|---|
| Volume | Shares traded | Confirms breakouts | Varies by time of day and news |
| OBV (On-Balance Volume) | Running total of up/down volume | Divergences with price | Crude |
| VWAP | Volume-weighted average price for the day | Intraday fair-value benchmark | Resets daily; mainly for day traders |
| Accumulation/Distribution, Chaikin Money Flow | Buying vs selling pressure | Confirmation | Noisy |
| Volume Profile | Volume traded at each price level | Support/resistance zones | Needs good data |

## Price-action tools

- **Support and resistance:** price levels where buying or selling has repeatedly appeared.
- **Trend lines and channels:** lines drawn along highs or lows.
- **Fibonacci retracements** (38.2%, 50%, 61.8%): popular pullback levels. They're widely watched, but the evidence that they work is weak.
- **Pivot points:** levels calculated from yesterday's high, low and close, popular with day traders.
- **Candlestick patterns:** hammer, engulfing, doji, morning star and so on. Always test them before trusting them. Many perform close to random once costs are included.
- **Chart patterns:** head and shoulders, double top/bottom, flags, cup and handle.

## Fundamentals (for longer-term traders)

These include the price-to-earnings ratio (P/E), earnings growth, revenue growth, profit margins, debt-to-equity, free cash flow, dividend yield and earnings surprises. A popular blend combines fundamentals with momentum: strong earnings growth plus a rising share price. That's the core of the CAN SLIM approach and the SEPA approach described below.

**Golden rule:** combine *one* trend or filter indicator with *one* entry trigger and *one* exit or stop method, then backtest. Adding indicators usually adds overfitting, not edge.

# Chapter 14: Learning from Famous Traders and Investors

Study their *principles*, not their returns. Most of them lost money early on, and survivorship bias means we rarely hear about the thousands who tried the same things and failed.

| Name | Style | Key idea to borrow | Book to read |
|---|---|---|---|
| Warren Buffett | Value investing | Buy great businesses at fair prices and hold for years | *The Essays of Warren Buffett*; Berkshire Hathaway shareholder letters (free online) |
| Benjamin Graham | Value investing | "Margin of safety"; Mr Market's moods | *The Intelligent Investor* |
| Peter Lynch | Growth at a reasonable price | Invest in what you understand | *One Up on Wall Street* |
| Jesse Livermore | Speculation and trend | Let winners run, cut losers fast, the trend is your friend | *Reminiscences of a Stock Operator* (Edwin Lefèvre) |
| Richard Dennis and the Turtle Traders | Systematic trend following | Rules can be taught; Donchian breakouts plus ATR position sizing | *Way of the Turtle* (Curtis Faith) |
| Ed Seykota | Systematic trend following | Follow the trend; manage risk and psychology | Interviewed in *Market Wizards* |
| Paul Tudor Jones | Global macro | Defence first; never average down on losers | Interviewed in *Market Wizards* |
| George Soros | Global macro | Reflexivity; size up when you're very confident | *The Alchemy of Finance* |
| Stanley Druckenmiller | Macro | Big bets only when the odds are strongly in your favour; protect capital | Interviews and talks (search online) |
| Jim Simons and Renaissance Technologies | Quantitative | Data, statistics, many small edges, strict testing | *The Man Who Solved the Market* (Gregory Zuckerman) |
| Ray Dalio | Macro and diversification | Principles, diversification, the "All Weather" portfolio | *Principles* |
| William O'Neil | Growth momentum (CAN SLIM) | Buy leaders breaking out of sound bases, cut losses at around 7–8% | *How to Make Money in Stocks* |
| Mark Minervini | Growth momentum (SEPA) | Trend template, volatility contraction, tight stops | *Trade Like a Stock Market Wizard* |
| Linda Raschke | Short-term swing trading | Simple, repeatable setups; discipline | *Street Smarts* (with Laurence Connors) |
| John Bogle | Index investing | Low costs win; most active traders underperform the index | *The Little Book of Common Sense Investing* |

**More essential reading:** Jack Schwager's *Market Wizards* series (interviews with top traders); *Trading in the Zone* (Mark Douglas), on psychology; *Thinking, Fast and Slow* (Daniel Kahneman), on decision biases; *Fooled by Randomness* (Nassim Taleb); *Evidence-Based Technical Analysis* (David Aronson), on testing indicators properly; *Algorithmic Trading* (Ernest Chan), for coders.

**Podcasts and channels:** *Chat With Traders*; *Top Traders Unplugged* (trend following); *Flirting with Models* (quant); *Masters in Business* (Bloomberg); *The Rational Reminder* (evidence-based investing); *Better Systems Trader*. For coding videos, search YouTube for "Python backtesting tutorial" and stick to channels that show code and costs, not profit screenshots.

**Avoid:** social media "gurus" selling signals or courses with Lamborghini photos, "guaranteed" returns, copy-trading anyone you can't verify, and anyone who asks you to send money or crypto to them. These are classic signs of scams. Check firms on the FCA register and the FCA warning list.

# Chapter 15: Start with a Paper Trading Account, Then Pick a Broker

## Why paper trade first

A paper (demo) account gives you virtual money to trade with real or delayed prices. You learn the platform, test your rules in real time and make your beginner mistakes for free. Plan on at least 3 months of paper trading, and longer for slower strategies.

**Limits of paper trading:** fills are often better than in real life, there's no emotional pain, and some demos don't simulate dividends, borrowing costs or slippage accurately. Treat paper profits as a best case.

## Brokers with paper or demo accounts

Features and fees change often, so always check the broker's own website and make sure it is FCA-authorised (UK) or regulated where you live. This list isn't a recommendation. It's a starting point for your own comparison.

| Broker / platform | Demo or paper | Good for | Notes |
|---|---|---|---|
| Interactive Brokers (IBKR) | Yes, paper account linked to a live account | Shares, ETFs, options, futures worldwide; API for automation | Powerful but complex; widely rated the best all-round UK paper account |
| Alpaca | Yes, free paper-only accounts for anyone worldwide, sign-up with email | US shares, ETFs and crypto via API; ideal for coding with Claude | Paper accounts start with $100k by default; free paper accounts use IEX data only and don't simulate dividends |
| eToro | Yes, virtual portfolio | Beginners, social/copy trading | Copy trading carries the risks of whoever you copy |
| IG | Yes | Spread betting and CFDs, huge range of markets | Leveraged products are high risk |
| Trading 212 | Yes (practice mode) | Stocks and ISA, simple app | CFDs on a separate account |
| XTB | Yes | Commission-free ETFs, ISA | CFDs also offered |
| Pepperstone / City Index / Capital.com / Plus500 | Yes | Forex and CFDs | Leveraged products are high risk |
| Saxo | Yes | Advanced traders, wide range | Higher minimums on some accounts |
| Freetrade, Hargreaves Lansdown, AJ Bell, Vanguard UK | Mostly no paper trading | Long-term investing, ISAs and SIPPs | Best home for "boring" long-term money |
| TradingView | Built-in paper trading | Charting and testing ideas with many connected brokers | Great charts; free plan has limits |

**CFDs and spread bets:** most retail accounts lose money with these leveraged products. If you're a beginner, stick to unleveraged shares and ETFs.

## Choosing a broker: checklist

- **Regulation:** FCA-authorised in the UK, and covered by FSCS protection for eligible cash and investments.
- **Costs:** commission, FX conversion fees (often the hidden big one), spreads, account fees and inactivity fees.
- **Markets:** does it offer exactly what your trading book trades?
- **Accounts:** ISA and SIPP if you're in the UK.
- **Tools:** paper trading, API access (if you'll automate with Claude), charting, alerts and order types (stop, stop-limit, trailing stop).
- **Support:** an easy way to reach a person when something goes wrong.

# Chapter 16: Websites, Data and Tools

**Charts and screening**

- TradingView: charts, indicators, Pine Script, paper trading.
- Finviz: stock screener and heat maps (US).
- StockCharts: classic technical charts and education.
- Koyfin: fundamentals and charts.

**Data and news**

- Yahoo Finance: free prices and fundamentals; the `yfinance` Python library.
- Investing.com: prices, an economic calendar and news.
- Alpha Vantage, Polygon.io and Tiingo: data APIs with free tiers.
- London Stock Exchange (RNS announcements) and Companies House for UK companies.
- SEC EDGAR for US company filings.

**Learning**

- Investopedia: definitions and explanations.
- BabyPips: forex basics.
- The FCA's website: scams, consumer warnings and the register.
- MoneyHelper: free, impartial UK guidance on money and investing.

**Backtesting and coding**

- Python libraries: pandas, NumPy, yfinance, Backtrader, vectorbt, backtesting.py.
- QuantConnect: a cloud backtesting platform.
- Google Colab: free Python in your browser.
- Claude Code: an AI coding assistant that can write, run and fix your scripts.

**Journaling**

- A simple spreadsheet works fine.
- Dedicated journals: TraderSync, Edgewonk, Tradervue.

**Prompt idea:** *"Compare TradingView, Finviz and Koyfin for a beginner swing trader in the UK. What does each do best, and what are the free plan's limits?"*

# Chapter 17: UK Tax, Accounts and Paperwork (General Information)

Rules change and depend on your situation, so check GOV.UK or speak to an accountant.

- **ISA:** gains and income inside a Stocks and Shares ISA are free of UK tax, up to the annual allowance.
- **SIPP:** a pension wrapper with tax relief on contributions, but money is locked away until pension age.
- **Capital Gains Tax:** applies to profits on shares outside an ISA or SIPP above the annual exempt amount. Keep records of every buy and sell.
- **Dividends:** taxed above the dividend allowance when held outside an ISA.
- **Spread betting:** profits are usually free of Capital Gains Tax for most individuals. That doesn't make it safer, and losses can't be offset.
- **Trading as a business:** if HMRC considers you a trader rather than an investor, different rules apply. Get advice.
- **Keep records:** a trade log with dates, prices, fees and currency rates makes tax time easy. Claude can help turn a broker's export into a tidy capital gains summary, but check its arithmetic.

# Your One-Page Trading Book Template

- **Markets I trade:**
- **Time I'll spend per week:**
- **Entry rule (exact):**
- **Exit rules (stop, target, time):**
- **Risk per trade (% of account):**
- **Maximum daily loss / maximum drawdown:**
- **Costs assumed:**
- **Backtest results (period, return, drawdown, trades):**
- **Paper-trading start date and results:**
- **Monthly review date:**
- **What makes me stop and rethink:**

# About This Book

Written with the help of Claude (Anthropic). Produced by Xmas-world Books. This book is for education only and is not financial advice.

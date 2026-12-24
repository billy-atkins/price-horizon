## Expressions

How an expression is written wherever a construct computes or tests a value. Each construct that writes expressions writes them in FEEL. Its section says which of its parts they are:
- [`specs/methodology/modeling-constructs.md § Constructs § Decision Table`](/specs/methodology/modeling-constructs.md#decision-table);
- [`specs/methodology/modeling-constructs.md § Constructs § State Machine`](/specs/methodology/modeling-constructs.md#state-machine);
- [`specs/methodology/modeling-constructs.md § Constructs § Algorithm`](/specs/methodology/modeling-constructs.md#algorithm);
- [`specs/methodology/modeling-constructs.md § Constructs § DAG`](/specs/methodology/modeling-constructs.md#dag);
- [`specs/methodology/modeling-constructs.md § Constructs § Constraint`](/specs/methodology/modeling-constructs.md#constraint);
- [`specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact`](/specs/methodology/modeling-constructs.md#fact).

[`§ Expressions § FEEL`](#feel) states FEEL in the canon's own words. Each statement there cites the section of DMN it rests on. So an author and a reader write and read an expression from this file, with no need to recall FEEL. Where this file is silent, FEEL means what DMN's chapter 10 says ([`specs/methodology/external-references.md § External References [Name: DMN]`](/specs/methodology/external-references.md#external-references)). A construct's section says which of FEEL's forms the construct's checks decide and which it leaves to reading. The section also states any writing of FEEL's that the construct narrows to one.

### FEEL

FEEL is the Friendly Enough Expression Language, the expression language of DMN ([`specs/methodology/external-references.md § External References [Name: DMN]`](/specs/methodology/external-references.md#external-references)), its section 10.1. The canon adopts it whole. The canon's departures from it, each mapped onto the element of DMN it departs from, as [`specs/methodology/sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard`](/specs/methodology/sourcing-and-citation/external-reference.md#a-mapping-onto-a-standard) has a mapping written:

**Table Name:** DMN Elements \
**Reference Key:** DMN \
**Required:** Section, Treatment

| DMN | Section | Treatment | Departs For | Why |
|---|---|---|---|---|
| string literal | 10.3.2.3.2 | differs: a word written plain in a Decision Table's cell stands for the string FEEL writes in quotes ([`specs/methodology/modeling-constructs.md § Constructs § Decision Table`](/specs/methodology/modeling-constructs.md#decision-table)) | the canon's form | a table's cells read as the words a reader means, where quotes around every word bury them, and a check still reads each as a string |
| number | 10.3.2.3.1 | differs: a construct may state its system's own precision and rounding mode, as [`§ Expressions § FEEL § Arithmetic and Time`](#arithmetic-and-time) states it | the standard's gap | a spec states the values its system gives, and a system computing to another precision, as a ledger does, gives values FEEL's would not |
| ItemDefinition | 7.3.3 | differs: the canon adds the unit a number is counted in, the function a derived value is given by, the value a fact has as its entity is created and whether the fact may be absent, each a field of [`specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact`](/specs/methodology/modeling-constructs.md#fact). It adds the decimal places a value written to a fact is rounded to, as [`§ Expressions § FEEL § Arithmetic and Time`](#arithmetic-and-time) states it | the standard's gap | a construct's checks and its reader need each of these, and an item definition has a place for none. A system stores a value to the decimal places it holds, as money to its minor units, and a spec states the value stored |
| years and months duration | 9.4, 10.3.2.15 Table 57 | differs: added to a date or a date and time, a day the month lacks is that month's last day, as [`§ Expressions § FEEL § Arithmetic and Time`](#arithmetic-and-time) states it, where FEEL's Table 57 keeps the day | the standard's gap | DMN gives two answers. FEEL's Table 57 keeps a day the month lacks, which makes no date. S-FEEL adds as XPath's `op:add-yearMonthDuration-to-date` does, pinning the day to the month's last. DMN's issue on the two, DMN17-7, is deferred to a later version. A spec needs one answer, and S-FEEL, XPath and most libraries give the pinned day |
| BusinessKnowledgeModel | 6.3.9, 6.3.14 | differs: the canon's functions are in scope in every expression, as FEEL's built-in functions are, as [`§ Expressions § FEEL § The Canon's Functions`](#the-canons-functions) has them, where a decision names each business knowledge model it calls as a knowledge requirement | the canon's form | a construct's cell names no requirements, and a function every spec shares then reads the same wherever it is called |

#### Its Values

Every FEEL value has a type (DMN 10.3.2.1, 10.3.2.3):

**Reference Key:** Type \
**Required:** Written, What It Holds

| Type | Written | What It Holds |
|---|---|---|
| number | `12`, `-0.5`, `1.2e3` | a decimal of up to 34 significant digits, rounded to the nearest, a tie to the even neighbor. It has no infinity and no not-a-number, and `null` stands for either. `1` and `1.00` are equal (DMN 10.3.2.3.1) |
| string | `"Gold"`, a backslash before a quote, an apostrophe, a backslash, `n`, `r`, `t`, or a `u` and a code point | a sequence of characters (DMN 10.3.2.3.2) |
| boolean | `true`, `false` | a yes or a no (DMN 10.3.2.3.3) |
| date | `date("2024-07-01")`, `@"2024-07-01"`, `date(2024, 7, 1)` | a year, a month and a day of the Gregorian calendar (DMN 10.3.2.3.5, Table 79) |
| time | `time("09:00:00")`, `@"09:00:00Z"` | an hour, a minute, a second and, where it has one, an offset from UTC or a time zone. One with neither is a local time of day (DMN 10.3.2.3.4) |
| date and time | `date and time("2024-07-01T09:00:00Z")`, `@"2024-07-01T09:00:00@Europe/Paris"` | a date, and a time as a time holds one (DMN 10.3.2.3.6) |
| days and time duration | `duration("P3DT2H")`, `@"PT12H"` | days, hours, minutes and seconds (DMN 10.3.2.3.7) |
| years and months duration | `duration("P1Y6M")`, `@"P18M"` | years and months. `P18M` equals `P1Y6M` (DMN 10.3.2.3.8) |
| list | `[1, 2, 3]`, `[]` | values in order, of any types, a list among them (DMN 10.3.2.5) |
| context | `{rate: 0.05, "due date": @"2024-07-01"}` | entries, each a name or a string and the value it holds, in order (DMN 10.3.2.6) |
| range | `[1..10)`, `]1..10[`, `>= 18`, `< @"2025-01-01"` | the values between two ends, or every value on one side of one end. Between two ends, an end is included by a bracket facing the values. It is left out by a parenthesis or a bracket facing away. Every value on one side of one end is written by a comparison and that end (DMN 10.3.2.7, grammar rules 7 to 12) |
| function | `function(amount, rate) amount * rate` | parameters and the expression they give a value by (DMN 10.3.2.8) |

The writing `(..x)` belongs to the string that `range` reads and never to an expression (DMN 10.3.1.2, grammar rule 66). The type `Null` has one value, `null`. It represents an absent or unknown value. It can result from an operation outside its domain (DMN 10.3.2.1, 10.3.2.16). The two kinds of duration are different types. A date, a time and a date and time are different types too. A date stands for its midnight UTC where a date and time is wanted (DMN 10.3.2.9.4). See example [`§ Expressions § FEEL § Its Values § Example of reading an open range from a string`](#example-of-reading-an-open-range-from-a-string).

##### Example of reading an open range from a string

###### Example Introductions

**Records:**
  - **Name:** reading-an-open-range-from-a-string \
    **Purpose:** Example to follow \
    **Expected Behavior:** Use comparison syntax in an expression and range-string syntax only inside the parser.

###### Specimen

`< 2` is the expression. `range("(..2)")` constructs the same open range from a string.

#### Names

A name is words, as `days in arrears`, `loan's balance` or `Income+Expenses`. Each word opens with a letter, `?` or `_`. It holds letters, digits, `?` and `_`. Spaces separate the words. Any of `.`, `/`, `-`, `'`, `+` and `*` may stand between them. Spaces between words count once, however many there are (DMN 10.3.1.2, grammar rules 25 to 30; 10.3.1.4). A name cannot open with a kept word. A later word of a name may be a kept word (DMN 10.3.1.4). Where a name holds an operator or a word FEEL keeps, the words are matched from the left against the names in scope, and the longest match wins. Parentheses delimit a name (DMN 10.3.1.6). See example [`§ Expressions § FEEL § Names § Example of distinguishing a name from subtraction`](#example-of-distinguishing-a-name-from-subtraction).

The names in scope, by where they are read (DMN 10.3.2.5, 10.3.2.11, 10.3.2.14):

**Reference Key:** Where \
**Required:** Names In Scope

| Where | Names In Scope |
|---|---|
| anywhere in a construct | the names the construct declares, such as a fact, a Facts record or a Reads item, and every built-in function |
| inside a filter | `item`, naming the item tested. Where that item is a context, its entries too. Where the context holds an entry named `item`, `item` names that entry |
| inside a `for` | the name each `in` gives its item, and `partial`, naming the list of results already given |
| inside a `some` or an `every` | the name each `in` gives its item |
| inside a context's entry | the names of the entries before it |
| inside a unary test | `?`, naming the value tested |
| inside a function | the function's parameters, naming what it is given, and the names in scope where the function is written |

DMN 10.3.1.4 defines the words FEEL keeps.

**Reference Key:** Kept Word

| Kept Word |
|---|
| and |
| between |
| else |
| every |
| external |
| false |
| for |
| function |
| if |
| in |
| instance |
| not |
| null |
| of |
| or |
| return |
| satisfies |
| some |
| then |
| true |

##### Example of distinguishing a name from subtraction

###### Example Introductions

**Records:**
  - **Name:** distinguishing-a-name-from-subtraction \
    **Purpose:** Example to follow \
    **Expected Behavior:** Read the longest name in scope.

###### Specimen

When `a-b` is a declared name, `a-b` reads it. With `a` and `b` in scope, `(a)-(b)` subtracts.

#### Its Expressions

An expression's form decides how tightly it binds. Within arithmetic, a sign before a value binds tightest, then `**`, then `*` and `/`, then `+` and `-`. Operators that bind alike are applied from left to right. See example [`§ Expressions § FEEL § Its Expressions § Example of applying multiplication before addition`](#example-of-applying-multiplication-before-addition). The forms an expression takes, from the loosest to the tightest (DMN 10.3.1.2, grammar rules 2, 4 and 44 to 52, and the precedence stated beneath them):

**Reference Key:** Form \
**Required:** Written, Gives

| Form | Written | Gives |
|---|---|---|
| a loop | `for x in list return e`. Several `x in list` are separated by commas. A list is also written `1..10` or `@"2024-01-01"..@"2024-12-31"`, counting by one or by a day. Such a list counts down where its start is the greater | a list of `e` for each `x`, in order. With several lists, the last varies fastest (DMN 10.3.2.14) |
| a choice | `if c then a else b` | `a` where `c` is `true`. `b` otherwise, `null` and `false` alike (DMN Table 49) |
| a quantifier | `some x in list satisfies c`, `every x in list satisfies c` | `true` for `some` where `c` holds for some item. `true` for `every` where `c` holds for every item. An empty list gives `false` for `some`. It gives `true` for `every` (DMN Table 49) |
| a disjunction | `a or b` | a boolean or `null`, as [`§ Expressions § FEEL § Null and Three-Valued Logic`](#null-and-three-valued-logic) has it |
| a conjunction | `a and b` | a boolean or `null`, as [`§ Expressions § FEEL § Null and Three-Valued Logic`](#null-and-three-valued-logic) has it |
| a comparison | `a = b`, `a != b`, `a < b`, `a <= b`, `a > b`, `a >= b`; `a between b and c`; `a in t`, `a in (t, u)` | `true` or `false`, or `null` as [`§ Expressions § FEEL § Null and Three-Valued Logic`](#null-and-three-valued-logic) has it. `between` is `a >= b and a <= c`. `in` tests `a` by a unary test, or any of several. Its test is neither `-` nor `not(…)`. Only a whole cell writes those (DMN 10.3.1.2, grammar rule 49; Tables 52 to 55) |
| arithmetic | `a + b`, `a - b`, `a * b`, `a / b`, `a ** b`, `-a` | as [`§ Expressions § FEEL § Arithmetic and Time`](#arithmetic-and-time) has it (DMN 10.3.1.2). See example [`§ Expressions § FEEL § Its Expressions § Example of evaluating a negated base`](#example-of-evaluating-a-negated-base). |
| a test of type | `a instance of number`, `a instance of list<string>` | `true` where `a` is a value of the type. A null operand tests true only for the type `Null`. It tests false for every other valid target type (DMN Table 61) |
| a path | `loan.balance`, `due date.year` | a context's entry, a date's, a time's or a duration's part, or a range's end. On a list, a list of each item's (DMN Tables 64 to 67) |
| a filter or an index | `list[item > 2]`, `list[1]`, `list[-1]` | for a filter, the items for which the test is `true`. For an index, the item at that place, the first `1` and the last `-1`. An index past the end gives `null` (DMN 10.3.2.5, Table 68) |
| a call | `f(a, b)`, `f(rate: 0.05, amount: a)` | the function's value for those arguments. Where arguments are given by place, every parameter is given one, but for a parameter that [`§ Expressions § FEEL § Its Functions`](#its-functions) lets be left out or given many times. Where arguments are given by the parameters' names, a parameter no argument names is `null` (DMN 10.3.2.13.5, Table 63) |
| a value | a literal, a name, a list, a context, a range, a function, or an expression in parentheses | itself |

A comment is `//` to the line's end or `/*` to `*/` (DMN 10.3.1.2).

##### Example of evaluating a negated base

###### Example Introductions

**Records:**
  - **Name:** evaluating-a-negated-base \
    **Purpose:** Example to follow \
    **Expected Behavior:** Apply the unary minus before exponentiation.

###### Specimen

`-4 ** 2` gives 16. Write `(-4) ** 2` to make the base explicit.

##### Example of applying multiplication before addition

###### Example Introductions

**Records:**
  - **Name:** applying-multiplication-before-addition \
    **Purpose:** Example to follow \
    **Expected Behavior:** Apply tighter operators first.

###### Specimen

`2 + 3 * 4` gives 14. In `14 = 2 + 12`, addition is evaluated before equality.

#### Unary Tests

A unary test is a test of one value, which that value meets or not, written without the value. It is what a Decision Table's condition cell, an Input Values item and a Facts record's Values hold where they cite no closed set ([`specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact`](/specs/methodology/modeling-constructs.md#fact)). The forms of a unary test (DMN 10.3.1.2, grammar rules 7, 8, 13 to 16; Table 55):
- `-`, met by any value;
- a comparison and an end, `< 10`, `>= date("2024-01-01")`, `= base rate`, `!= "Gold"`;
- a range, `[1..10)`, its ends values or expressions of one type;
- an expression. It is met where the value equals it. It is met where the expression is a list or a range holding the value. Where the expression names `?` for the value tested, it is met where the expression is `true`. See example [`§ Expressions § FEEL § Unary Tests § Example of testing an open interval`](#example-of-testing-an-open-interval).
- several of these separated by commas, met by any one;
- `not(…)` around one or more of these, met by what none of them is.

##### Example of testing an open interval

###### Example Introductions

**Records:**
  - **Name:** testing-an-open-interval \
    **Purpose:** Example to follow \
    **Expected Behavior:** Test the current value against both bounds.

###### Specimen

With minimum 2 and maximum 4, `? > minimum and ? < maximum` accepts 3 and excludes both endpoints.

#### Null and Three-Valued Logic

`and`, `or` and `not` take any value. The tables write `another` for a value that is no boolean, `null` among them. In a spec, a side of `and` or `or`, or what `not` is given, is an error where it can only be a value of another type. It answers no yes or no, so it was written by mistake. A choice's condition and a quantifier's test are held to the same. What `and` and `or` give, with `a` and `b` in either order (DMN 10.3.2.4, Tables 50 and 51):

**Reference Key:** `a`, `b` \
**Required:** `a and b`, `a or b`

| `a` | `b` | `a and b` | `a or b` |
|---|---|---|---|
| `true` | `true` | `true` | `true` |
| `true` | `false` | `false` | `true` |
| `true` | another | `null` | `true` |
| `false` | `false` | `false` | `false` |
| `false` | another | `false` | `null` |
| another | another | `null` | `null` |

`not` gives its result by the value it is given:

**Reference Key:** `a` \
**Required:** `not(a)`

| `a` | `not(a)` |
|---|---|
| `true` | `false` |
| `false` | `true` |
| another | `null` |

An equality with `null` is never `null`. `a = null` is `true` where `a` is `null`. It is `false` otherwise. `a != null` gives the opposite of each (DMN Table 49). So an absent value tested by a value gives `false`. See example [`§ Expressions § FEEL § Null and Three-Valued Logic § Example of testing an absent membership grade`](#example-of-testing-an-absent-membership-grade). Any other comparison of two values not of one type is `null` (DMN Tables 52 to 54). See example [`§ Expressions § FEEL § Null and Three-Valued Logic § Example of comparing values of different types`](#example-of-comparing-values-of-different-types). So an absent value tested by a comparison or a range gives `null`, which no test meets. A function given a value outside its parameters' domain gives `null` (DMN 10.3.2.16).

##### Example of comparing values of different types

###### Example Introductions

**Records:**
  - **Name:** comparing-values-of-different-types \
    **Purpose:** Example to follow \
    **Expected Behavior:** Return null for an ordered comparison with an absent value and for incomparable types.

###### Specimen

`"1" = 1` and `null < 5` both evaluate to `null`.

##### Example of testing an absent membership grade

###### Example Introductions

**Records:**
  - **Name:** testing-an-absent-membership-grade \
    **Purpose:** Example to follow \
    **Expected Behavior:** Distinguish an equality test on absence from a range test.

###### Specimen

The unary test `"Gold"` on `null` gives `false`. A numeric range tested against the same absence gives `null`.

#### Arithmetic and Time

Numbers add, subtract, multiply and divide, each result held to a number's precision ([`§ Expressions § FEEL § Its Values`](#its-values)). `a ** b` is `a` raised to the power `b`, both numbers (DMN 10.3.2.15). `-a` is a number or a duration `a` with its sign reversed (DMN 10.3.2.15). A division by zero, or a result too large or too small to hold, gives `null`. `decimal` and the rounding functions of [`§ Expressions § FEEL § Its Functions`](#its-functions) give a number the decimal places they are asked for (DMN Tables 57, 59, 60 and 76). Two strings added are joined, the first then the second (DMN Table 57).

**A system's own arithmetic.** FEEL's number is IEEE 754's decimal128 ([`specs/methodology/external-references.md § External References [Name: IEEE 754]`](/specs/methodology/external-references.md#external-references)), as DMN 10.3.2.3.1 has it. A system may compute otherwise. A construct may then state that system's arithmetic, a departure from DMN ([`§ Expressions § FEEL [DMN Elements.DMN: number]`](#feel)). What a system's own arithmetic decides:
- **A precision and a rounding mode.** A construct whose section gives the fields states the significant digits its system holds each operation's result to, and the mode it rounds by. Each operation's result is then rounded, by the mode's function, to the decimal places that many significant digits leave. An operation is each arithmetic operator applied, and each step a function aggregating numbers takes. `sum` adds and `product` multiplies its items one by one in their order, each result rounded.
- **Decimal places.** A value written to a fact whose Facts record states its decimal places ([`specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact`](/specs/methodology/modeling-constructs.md#fact)) is rounded to them by the writing construct's rounding mode. Where the construct states none, the value is rounded half even. A fact's decimal places are the same idea as a SQL column's scale in `DECIMAL(p, s)`. A Decision Table's outcome is among the values written. DMN's ItemDefinition rounds nothing. The canon's rounding too departs from DMN ([`§ Expressions § FEEL [DMN Elements.DMN: ItemDefinition]`](#feel)). Money a step computes by multiplying or dividing is written to a fact holding decimal places before a part of a fact takes it. A part of a fact holds no decimal places of its own. A sum or difference of money already held to decimal places needs no such writing, and neither does money a function gives.
- **The modes.** Each mode is named for the function DMN gives it (DMN Table 76). It rounds the value as [`§ Expressions § FEEL § Its Functions`](#its-functions) has that function round it:

**Reference Key:** Mode \
**Required:** Rounds As

| Mode | Rounds As |
|---|---|
| half even | `decimal` |
| half up | `round half up` |
| half down | `round half down` |
| up | `round up` |
| down | `round down` |
| ceiling | `ceiling` |
| floor | `floor` |

How dates, times and durations combine, every other pairing giving `null` (DMN Tables 57 and 59):

**Reference Key:** `a`, `b` \
**Required:** Gives

| `a` | `b` | Gives |
|---|---|---|
| date and time, or date | date and time, or date | `a - b`, a days and time duration, where both have an offset or neither has |
| time | time | `a - b`, a days and time duration |
| date, date and time or time | days and time duration | `a + b`, the instant that long after. `a - b`, the instant that long before. `b + a` as `a + b` |
| date or date and time | years and months duration | `a + b`, the same day of the month that many months after, the year carrying. `a - b`, the same day of the month that many months before, the year carrying. Where that month has no such day, that month's last day, as `@"2024-01-31" + @"P1M"` gives `@"2024-02-29"` and `@"2023-01-31" + @"P1M"` gives `@"2023-02-28"`. This departs from DMN ([`§ Expressions § FEEL [DMN Elements.DMN: years and months duration]`](#feel)). `b + a` as `a + b` |
| a duration | a duration of its kind | `a + b`, their sum. `a - b`, their difference. `a / b`, a number |
| a duration | a number | `a * b`, `b * a` and `a / b`, the duration that many times |

Each addition starts from the date before it in the expression, a pinned one included. So a pinned day stays pinned through the additions after it. See example [`§ Expressions § FEEL § Arithmetic and Time § Example of chaining two month additions`](#example-of-chaining-two-month-additions). A series of dates a month apart that adds each month's multiple to its first date, `start + @"P1M" * i`, starts each addition from that first date. So one pinned month leaves the next month's day as it was. A series kept on each month's last day takes each month's, `last day of month(start + @"P1M" * i)` ([`§ Expressions § FEEL § The Canon's Functions § Time`](#time)). See example [`specs/methodology/examples/time/calendar/monthly-due-dates.md § Monthly Due Dates § Example of calculating a monthly due date series`](/specs/methodology/examples/time/calendar/monthly-due-dates.md#example-of-calculating-a-monthly-due-date-series). Browse the calendar collection in [`specs/methodology/examples/time/calendar/`](/specs/methodology/examples/time/calendar).

The parts a path names, by the value holding them (DMN Tables 65 to 67):

**Reference Key:** Value \
**Required:** Parts

| Value | Parts |
|---|---|
| date | `year`, `month`, `day` and `weekday`, with Monday `1` |
| time | `hour`, `minute`, `second`, `time offset` and `timezone` |
| date and time | the parts of a date and those of a time |
| years and months duration | `years` and `months` |
| days and time duration | `days`, `hours`, `minutes` and `seconds` |
| range | `start`, `end`, `start included` and `end included` |

##### Example of chaining two month additions

###### Example Introductions

**Records:**
  - **Name:** chaining-two-month-additions \
    **Purpose:** Example to follow \
    **Expected Behavior:** Pin each addition against the preceding result.

###### Specimen

Adding one month to January 31, 2024 gives February 29. Adding one month to that result gives March 29.

#### Lists, Contexts and Functions

A list never changes: a function gives a new one. A value where a list is wanted is a list of that value alone. A list of one value where a value is wanted is that value (DMN 10.3.2.9.4). A filter's test reads its item as [`§ Expressions § FEEL § Names`](#names) has it (DMN 10.3.2.5). See example [`§ Expressions § FEEL § Lists, Contexts and Functions § Example of filtering overdue installments`](#example-of-filtering-overdue-installments).

A context never changes either. `context put` gives a new one, in which every entry it does not set holds what that entry held. So an entry derived from others is not derived again when they change. A context's entry may read the entries before it, never itself or one after it (DMN 10.3.2.6). What a function's body may name is as [`§ Expressions § FEEL § Names`](#names) has it. A function written as a context's entry is named by that entry's name (DMN 10.3.2.13.2, 10.3.2.13.4).

A type in `instance of` or a function's parameter is a type's name from [`§ Expressions § FEEL § Its Values`](#its-values), `Any`, `Null`, `list<T>`, `range<T>`, `context<name: T, …>` or `function<T, …> -> U` (DMN 10.3.1.2, grammar rule 52; 10.3.2.9).

##### Example of filtering overdue installments

###### Example Introductions

**Records:**
  - **Name:** filtering-overdue-installments \
    **Purpose:** Example to follow \
    **Expected Behavior:** Evaluate the predicate against each item.

###### Specimen

Given due dates April 1 and April 3 and a current date of April 2, `installments[due date < today()]` returns only the April 1 installment.

#### Its Functions

A built-in function is called as [`§ Expressions § FEEL § Its Expressions`](#its-expressions) has a call. Its parameters' names are those its Takes cell gives. Its Accepts Items is `true` where the items of the list may be supplied as separate arguments. A parameter marked `?` is given or left out. One marked `…` is given any number of times. A function taking no parameter is written `()`, its empty parameter list. A number giving a place, as `position` does, is a whole number counting from `1` at the start or `-1` at the end. A function whose signatures differ in their parameters' names is given a row for each. Every function FEEL builds in (DMN 10.3.4):

**Reference Key:** Function, Takes \
**Required:** Gives, Accepts Items, Does

| Function | Takes | Gives | Accepts Items | Does |
|---|---|---|---|---|
| date | from | date | false | the date a date string or a date and time holds (DMN Table 72) |
| date | year, month, day | date | false | the date of those numbers (DMN Table 72) |
| date and time | date, time | date and time | false | the date at that time (DMN Table 72) |
| date and time | from | date and time | false | the date and time a string holds (DMN Table 72) |
| time | from | time | false | the time a string, a time or a date and time holds (DMN Table 72) |
| time | hour, minute, second, offset? | time | false | the time of those numbers, at that offset (DMN Table 72) |
| number | from, grouping separator, decimal separator | number | false | the number a string writes with those separators (DMN Table 72) |
| string | from | string | false | a value written as a string (DMN Table 72) |
| duration | from | duration | false | the duration a string holds, of either kind (DMN Table 72) |
| years and months duration | from, to | years and months duration | false | the whole years and months between two dates (DMN Table 72) |
| range | from | range | false | the range a string writes, `(..x)` and `[x..)` among its writings (DMN Table 72) |
| not | negand | boolean | false | its negation (DMN Table 73) |
| substring | string, start position, length? | string | false | the characters from that place on, or that many (DMN Table 74) |
| string length | string | number | false | how many characters it holds (DMN Table 74) |
| upper case | string | string | false | it in capitals (DMN Table 74) |
| lower case | string | string | false | it in small letters (DMN Table 74) |
| substring before | string, match | string | false | what comes before the match, or `""` (DMN Table 74) |
| substring after | string, match | string | false | what comes after the match, or `""` (DMN Table 74) |
| replace | input, pattern, replacement, flags? | string | false | each match of a regular expression replaced (DMN Table 74) |
| contains | string, match | boolean | false | whether it holds the match (DMN Table 74) |
| starts with | string, match | boolean | false | whether it opens with the match (DMN Table 74) |
| ends with | string, match | boolean | false | whether it ends with the match (DMN Table 74) |
| matches | input, pattern, flags? | boolean | false | whether a regular expression matches it (DMN Table 74) |
| split | string, delimiter | list | false | the parts between each match of a regular expression (DMN Table 74) |
| string join | list, delimiter? | string | false | the strings joined, by the delimiter where given. A `null` among them is left out (DMN Table 74) |
| list contains | list, element | boolean | false | whether the list holds the element (DMN Table 75) |
| count | list | number | false | how many items it holds (DMN Table 75) |
| min | list | item | true | the least item. `null` where the list is empty (DMN Table 75) |
| max | list | item | true | the greatest item. `null` where the list is empty (DMN Table 75) |
| sum | list | number | true | the numbers' sum. `null` where the list is empty (DMN Table 75) |
| mean | list | number | true | the numbers' mean (DMN Table 75) |
| all | list | boolean | true | `false` where an item is `false`. `true` where the list is empty or every item is `true`. `null` otherwise (DMN Table 75) |
| any | list | boolean | true | `true` where an item is `true`. `false` where the list is empty or every item is `false`. `null` otherwise (DMN Table 75) |
| sublist | list, start position, length? | list | false | the items from that place on, or that many (DMN Table 75) |
| append | list, item… | list | false | the list with the items added at its end (DMN Table 75) |
| concatenate | list… | list | false | the lists joined in order (DMN Table 75) |
| insert before | list, position, newItem | list | false | the list with the item put before that place (DMN Table 75) |
| remove | list, position | list | false | the list without the item at that place (DMN Table 75) |
| list replace | list, position, newItem | list | false | the list with the item at that place replaced (DMN Table 75) |
| list replace | list, match, newItem | list | false | the list with an item replaced wherever the function `match`, given that item and the new item, gives `true` (DMN Table 75) |
| reverse | list | list | false | its items in the opposite order (DMN Table 75) |
| index of | list, match | list | false | the places, ascending, of each item equal to the match (DMN Table 75) |
| union | list… | list | false | the lists joined, each item once (DMN Table 75) |
| distinct values | list | list | false | its items, each once, in the order first met (DMN Table 75) |
| flatten | list | list | false | its items with every list among them opened into its own items (DMN Table 75) |
| product | list | number | true | the numbers' product (DMN Table 75) |
| median | list | number | true | the middle number once sorted, or the mean of the two middle ones (DMN Table 75) |
| stddev | list | number | true | the sample standard deviation. `null` for fewer than two (DMN Table 75) |
| mode | list | list | true | the numbers occurring most, ascending (DMN Table 75) |
| decimal | n, scale | number | false | it to that many decimal places, a tie to the even neighbor (DMN Table 76) |
| floor | n, scale? | number | false | it rounded down, to that many decimal places where given (DMN Table 76) |
| ceiling | n, scale? | number | false | it rounded up, to that many decimal places where given (DMN Table 76) |
| round up | n, scale | number | false | it rounded away from zero to that many decimal places (DMN Table 76) |
| round down | n, scale | number | false | it rounded toward zero to that many decimal places (DMN Table 76) |
| round half up | n, scale | number | false | it to that many decimal places, a tie away from zero (DMN Table 76) |
| round half down | n, scale | number | false | it to that many decimal places, a tie toward zero (DMN Table 76) |
| abs | n | n's type | false | its value without its sign, a number's or a duration's (DMN Table 76) |
| modulo | dividend, divisor | number | false | the remainder, of the divisor's sign (DMN Table 76) |
| sqrt | number | number | false | its square root. `null` for a negative (DMN Table 76) |
| log | number | number | false | its natural logarithm (DMN Table 76) |
| exp | number | number | false | e to its power (DMN Table 76) |
| odd | number | boolean | false | whether it is odd (DMN Table 76) |
| even | number | boolean | false | whether it is even (DMN Table 76) |
| is | value1, value2 | boolean | false | whether the two are the same value. A time with an offset is never the same as one without (DMN Table 77) |
| before | point1, point2 | boolean | false | whether the first comes before the second (DMN Table 78) |
| before | point, range | boolean | false | whether the point comes before every value of the range (DMN Table 78) |
| before | range, point | boolean | false | whether every value of the range comes before the point (DMN Table 78) |
| before | range1, range2 | boolean | false | whether every value of the first comes before every value of the second (DMN Table 78) |
| after | point1, point2 | boolean | false | whether the first comes after the second (DMN Table 78) |
| after | point, range | boolean | false | whether the point comes after every value of the range (DMN Table 78) |
| after | range, point | boolean | false | whether every value of the range comes after the point (DMN Table 78) |
| after | range1, range2 | boolean | false | whether every value of the first comes after every value of the second (DMN Table 78) |
| meets | range1, range2 | boolean | false | whether the first ends, included, where the second starts, included (DMN Table 78) |
| met by | range1, range2 | boolean | false | whether the second ends, included, where the first starts, included (DMN Table 78) |
| overlaps | range1, range2 | boolean | false | whether the two share a value (DMN Table 78) |
| overlaps before | range1, range2 | boolean | false | whether the two share a value, the first starting before and ending within the second (DMN Table 78) |
| overlaps after | range1, range2 | boolean | false | whether the two share a value, the first starting within and ending after the second (DMN Table 78) |
| finishes | point, range | boolean | false | whether the range ends, included, at the point (DMN Table 78) |
| finishes | range1, range2 | boolean | false | whether the first ends where the second ends and lies within it (DMN Table 78) |
| finished by | range, point | boolean | false | whether the range ends, included, at the point (DMN Table 78) |
| finished by | range1, range2 | boolean | false | whether the second ends where the first ends and lies within it (DMN Table 78) |
| includes | range, point | boolean | false | whether the range holds the point (DMN Table 78) |
| includes | range1, range2 | boolean | false | whether the first holds every value of the second (DMN Table 78) |
| during | point, range | boolean | false | whether the range holds the point (DMN Table 78) |
| during | range1, range2 | boolean | false | whether the second holds every value of the first (DMN Table 78) |
| starts | point, range | boolean | false | whether the range starts, included, at the point (DMN Table 78) |
| starts | range1, range2 | boolean | false | whether the first starts where the second starts and lies within it (DMN Table 78) |
| started by | range, point | boolean | false | whether the range starts, included, at the point (DMN Table 78) |
| started by | range1, range2 | boolean | false | whether the second starts where the first starts and lies within it (DMN Table 78) |
| coincides | point1, point2 | boolean | false | whether the two are equal (DMN Table 78) |
| coincides | range1, range2 | boolean | false | whether the two have the same ends, each included alike (DMN Table 78) |
| day of year | date | number | false | the day's number in its year (DMN Table 79) |
| day of week | date | string | false | the day's name, `"Monday"` to `"Sunday"` (DMN Table 79) |
| month of year | date | string | false | the month's name, `"January"` to `"December"` (DMN Table 79) |
| week of year | date | number | false | the ISO 8601 week's number (DMN Table 79) |
| sort | list, precedes | list | false | its items sorted. The function `precedes` takes two items and gives `true` where the first is to stand before the second (DMN 10.3.4.9) |
| get value | m, key | item | false | the entry of that name a context holds (DMN Table 81) |
| get entries | m | list | false | a context's entries, each a context of its `key` and its `value` (DMN Table 81) |
| context | entries | context | false | the context those entries hold, each a context of a `key` and a `value` (DMN Table 81) |
| context put | context, key, value | context | false | the context with that entry set (DMN Table 81) |
| context put | context, keys, value | context | false | the context with one entry set, at any depth. `keys` lists the names leading down to that entry (DMN Table 81) |
| context merge | contexts | context | false | the contexts' entries in one. A later one wins (DMN Table 81) |
| now | `()` | date and time | false | the instant it is read (DMN Table 82) |
| today | `()` | date | false | the day it is read (DMN Table 82) |

`now()` and `today()` read the wall clock. So a construct reading time reads them as [`specs/methodology/modeling-constructs.md § Time`](/specs/methodology/modeling-constructs.md#time) has a construct read the wall clock.

#### The Canon's Functions

A need FEEL's built-in functions do not meet is met by a function of the canon's own, written once here. Its body is a FEEL expression over its parameters. Such a function is DMN's business knowledge model, a named function whose logic is FEEL (DMN 6.3.9). Its parameters are what its logic needs. A parameter whose values a standard names takes them by that standard's names, as `adjust` takes FpML's business day conventions ([`specs/methodology/external-references.md § External References [Name: FpML]`](/specs/methodology/external-references.md#external-references)). The canon's functions are grouped by subject. Each group is a section named in the word the canon uses for that subject everywhere. A function, its rule and its worked examples then sit under one name. A function's body calls FEEL's built-in functions and the functions before it, in its group's table or a group above, never itself or one after it. In DMN too, a business knowledge model never requires itself, directly or indirectly (DMN 6.3.9). Each function is in scope in every FEEL expression, as FEEL's built-in functions are. This departs from DMN ([`§ Expressions § FEEL [DMN Elements.DMN: BusinessKnowledgeModel]`](#feel)). Each is called as [`§ Expressions § FEEL § Its Expressions`](#its-expressions) has a call.

##### Time

The canon's functions on dates, beside DMN's temporal functions, its group for the functions computing on a date (DMN 10.3.4.8).

**A calendar.** A calendar of business days is a context of the type `context<weekend: list<number>, holidays: list<date>>`. Its `weekend` holds the days of the week no business is done on, each its number as a date's `weekday` gives it ([`§ Expressions § FEEL § Arithmetic and Time`](#arithmetic-and-time)). Its `holidays` holds the other dates no business is done on. Its weekend leaves at least one day of the week. So a search for `k` business days finds them within `7 * (k + n)` days running, where `n` is the count of the calendar's holidays. Those days hold at least `k + n` days of the week outside the weekend. The holidays take at most `n` of them. At least `k` business days are left. Each search this section's functions make looks across that many days or more.

**Its functions.** Each row's Takes gives each parameter its type as FEEL names one. Its Values gives the values a parameter is held to where they are closed:

**Reference Key:** Function \
**Required:** Takes, Gives, Values, Does, Body

| Function | Takes | Gives | Values | Does | Body |
|---|---|---|---|---|---|
| last day of month | day: date | date | none | the last day of the day's month | `date(day.year, day.month, 1) + @"P1M" - @"P1D"` |
| business day? | day: date, calendar: context<weekend: list<number>, holidays: list<date>> | boolean | none | whether the day is neither one of the calendar's weekend days nor one of its holidays | `not(list contains(calendar.weekend, day.weekday)) and not(list contains(calendar.holidays, day))` |
| following business day | day: date, calendar: context<weekend: list<number>, holidays: list<date>> | date | none | the day where it is a business day. Otherwise the first business day after it | `(for i in 0..7 * (count(calendar.holidays) + 1) return day + @"P1D" * i)[business day?(item, calendar)][1]` |
| preceding business day | day: date, calendar: context<weekend: list<number>, holidays: list<date>> | date | none | the day where it is a business day. Otherwise the last business day before it | `(for i in 0..7 * (count(calendar.holidays) + 1) return day - @"P1D" * i)[business day?(item, calendar)][1]` |
| adjust | day: date, convention: string, calendar: context<weekend: list<number>, holidays: list<date>> | date | `convention`: `"FOLLOWING"`, `"MODFOLLOWING"`, `"PRECEDING"`, `"MODPRECEDING"`, `"NONE"` | the day moved to a business day by FpML's business day convention of that name. `"FOLLOWING"` gives the following business day. `"MODFOLLOWING"` gives the following one unless it falls outside the original calendar month and year. It gives the preceding one then. `"PRECEDING"` and `"MODPRECEDING"` give the same toward the days before. `"NONE"` gives the day unmoved | `if convention = "FOLLOWING" then following business day(day, calendar) else if convention = "PRECEDING" then preceding business day(day, calendar) else if convention = "MODFOLLOWING" then (if following business day(day, calendar).year = day.year and following business day(day, calendar).month = day.month then following business day(day, calendar) else preceding business day(day, calendar)) else if convention = "MODPRECEDING" then (if preceding business day(day, calendar).year = day.year and preceding business day(day, calendar).month = day.month then preceding business day(day, calendar) else following business day(day, calendar)) else day` |
| add business days | from: date, days: number, calendar: context<weekend: list<number>, holidays: list<date>> | date | none | the business day standing `days` business days after `from`. A negative `days` counts back from `from`. Where `days` is `0`, the date `from` itself. Where `days` is fractional, `null` | `if days != floor(days) then null else if days = 0 then from else if days > 0 then (for i in 1..7 * (days + count(calendar.holidays) + 1) return from + @"P1D" * i)[business day?(item, calendar)][days] else (for i in 1..7 * (count(calendar.holidays) - days + 1) return from - @"P1D" * i)[business day?(item, calendar)][-days]` |

**Worked examples.** Dates computed by these functions and by FEEL's own arithmetic, written whole as a file would hold them, are in [`specs/methodology/examples/time/calendar/`](/specs/methodology/examples/time/calendar). See example [`specs/methodology/examples/time/calendar/settlement-dates.md § Settlement Dates § Example of settling a trade across nonworking days`](/specs/methodology/examples/time/calendar/settlement-dates.md#example-of-settling-a-trade-across-nonworking-days).

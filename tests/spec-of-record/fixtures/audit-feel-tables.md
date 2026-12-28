## Test Fixtures

**Records:**
  - **Fixture:** kept-words-listed-whole \
    **Holds:** a file containing FEEL's names, its keyed table listing the twenty words a name never opens with: and, between, else, every, external, false, for, function, if, in, instance, not, null, of, or, return, satisfies, some, then and true \
    **Snippet:**

      ```markdown
      ## Expressions

      ### FEEL

      #### Names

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
      ```

  - **Fixture:** kept-words-listed-with-unless \
    **Holds:** a file containing FEEL's names, its keyed table listing the words a name never opens with: the twenty words and, between, else, every, external, false, for, function, if, in, instance, not, null, of, or, return, some, then, true and unless, without satisfies \
    **Snippet:**

      ```markdown
      ## Expressions

      ### FEEL

      #### Names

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
      | some |
      | then |
      | true |
      | unless |
      ```

  - **Fixture:** built-in-functions-listed-whole \
    **Holds:** a file containing FEEL's built-in functions, a table headed Function, Takes, Gives, Accepts Items and Does of 104 rows, from date taking from to today taking `()`, count giving a number, its description containing an escaped pipe, with the rows for min, max, sum, mean, all, any, product, median, stddev and mode declaring that they accept list items as separate arguments \
    **Snippet:**

      ```markdown
      ## Expressions

      ### FEEL

      #### Its Functions

      **Reference Key:** Function, Takes

      | Function | Takes | Gives | Accepts Items | Does |
      | --- | --- | --- | --- | --- |
      | date | from | date | false | as FEEL builds it in |
      | date | year, month, day | date | false | as FEEL builds it in |
      | date and time | date, time | date and time | false | as FEEL builds it in |
      | date and time | from | date and time | false | as FEEL builds it in |
      | time | from | time | false | as FEEL builds it in |
      | time | hour, minute, second, offset? | time | false | as FEEL builds it in |
      | number | from, grouping separator, decimal separator | number | false | as FEEL builds it in |
      | string | from | string | false | as FEEL builds it in |
      | duration | from | duration | false | as FEEL builds it in |
      | years and months duration | from, to | years and months duration | false | as FEEL builds it in |
      | range | from | range | false | as FEEL builds it in |
      | not | negand | boolean | false | as FEEL builds it in |
      | substring | string, start position, length? | string | false | as FEEL builds it in |
      | string length | string | number | false | as FEEL builds it in |
      | upper case | string | string | false | as FEEL builds it in |
      | lower case | string | string | false | as FEEL builds it in |
      | substring before | string, match | string | false | as FEEL builds it in |
      | substring after | string, match | string | false | as FEEL builds it in |
      | replace | input, pattern, replacement, flags? | string | false | as FEEL builds it in |
      | contains | string, match | boolean | false | as FEEL builds it in |
      | starts with | string, match | boolean | false | as FEEL builds it in |
      | ends with | string, match | boolean | false | as FEEL builds it in |
      | matches | input, pattern, flags? | boolean | false | as FEEL builds it in |
      | split | string, delimiter | list | false | as FEEL builds it in |
      | string join | list, delimiter? | string | false | as FEEL builds it in |
      | list contains | list, element | boolean | false | as FEEL builds it in |
      | count | list | number | false | counts items such as cat\|dog |
      | min | list | item | true | as FEEL builds it in |
      | max | list | item | true | as FEEL builds it in |
      | sum | list | number | true | as FEEL builds it in |
      | mean | list | number | true | as FEEL builds it in |
      | all | list | boolean | true | as FEEL builds it in |
      | any | list | boolean | true | as FEEL builds it in |
      | sublist | list, start position, length? | list | false | as FEEL builds it in |
      | append | list, item… | list | false | as FEEL builds it in |
      | concatenate | list… | list | false | as FEEL builds it in |
      | insert before | list, position, newItem | list | false | as FEEL builds it in |
      | remove | list, position | list | false | as FEEL builds it in |
      | list replace | list, position, newItem | list | false | as FEEL builds it in |
      | list replace | list, match, newItem | list | false | as FEEL builds it in |
      | reverse | list | list | false | as FEEL builds it in |
      | index of | list, match | list | false | as FEEL builds it in |
      | union | list… | list | false | as FEEL builds it in |
      | distinct values | list | list | false | as FEEL builds it in |
      | flatten | list | list | false | as FEEL builds it in |
      | product | list | number | true | as FEEL builds it in |
      | median | list | number | true | as FEEL builds it in |
      | stddev | list | number | true | as FEEL builds it in |
      | mode | list | list | true | as FEEL builds it in |
      | decimal | n, scale | number | false | as FEEL builds it in |
      | floor | n, scale? | number | false | as FEEL builds it in |
      | ceiling | n, scale? | number | false | as FEEL builds it in |
      | round up | n, scale | number | false | as FEEL builds it in |
      | round down | n, scale | number | false | as FEEL builds it in |
      | round half up | n, scale | number | false | as FEEL builds it in |
      | round half down | n, scale | number | false | as FEEL builds it in |
      | abs | n | n's type | false | as FEEL builds it in |
      | modulo | dividend, divisor | number | false | as FEEL builds it in |
      | sqrt | number | number | false | as FEEL builds it in |
      | log | number | number | false | as FEEL builds it in |
      | exp | number | number | false | as FEEL builds it in |
      | odd | number | boolean | false | as FEEL builds it in |
      | even | number | boolean | false | as FEEL builds it in |
      | is | value1, value2 | boolean | false | as FEEL builds it in |
      | before | point1, point2 | boolean | false | as FEEL builds it in |
      | before | point, range | boolean | false | as FEEL builds it in |
      | before | range, point | boolean | false | as FEEL builds it in |
      | before | range1, range2 | boolean | false | as FEEL builds it in |
      | after | point1, point2 | boolean | false | as FEEL builds it in |
      | after | point, range | boolean | false | as FEEL builds it in |
      | after | range, point | boolean | false | as FEEL builds it in |
      | after | range1, range2 | boolean | false | as FEEL builds it in |
      | meets | range1, range2 | boolean | false | as FEEL builds it in |
      | met by | range1, range2 | boolean | false | as FEEL builds it in |
      | overlaps | range1, range2 | boolean | false | as FEEL builds it in |
      | overlaps before | range1, range2 | boolean | false | as FEEL builds it in |
      | overlaps after | range1, range2 | boolean | false | as FEEL builds it in |
      | finishes | point, range | boolean | false | as FEEL builds it in |
      | finishes | range1, range2 | boolean | false | as FEEL builds it in |
      | finished by | range, point | boolean | false | as FEEL builds it in |
      | finished by | range1, range2 | boolean | false | as FEEL builds it in |
      | includes | range, point | boolean | false | as FEEL builds it in |
      | includes | range1, range2 | boolean | false | as FEEL builds it in |
      | during | point, range | boolean | false | as FEEL builds it in |
      | during | range1, range2 | boolean | false | as FEEL builds it in |
      | starts | point, range | boolean | false | as FEEL builds it in |
      | starts | range1, range2 | boolean | false | as FEEL builds it in |
      | started by | range, point | boolean | false | as FEEL builds it in |
      | started by | range1, range2 | boolean | false | as FEEL builds it in |
      | coincides | point1, point2 | boolean | false | as FEEL builds it in |
      | coincides | range1, range2 | boolean | false | as FEEL builds it in |
      | day of year | date | number | false | as FEEL builds it in |
      | day of week | date | string | false | as FEEL builds it in |
      | month of year | date | string | false | as FEEL builds it in |
      | week of year | date | number | false | as FEEL builds it in |
      | sort | list, precedes | list | false | as FEEL builds it in |
      | get value | m, key | item | false | as FEEL builds it in |
      | get entries | m | list | false | as FEEL builds it in |
      | context | entries | context | false | as FEEL builds it in |
      | context put | context, key, value | context | false | as FEEL builds it in |
      | context put | context, keys, value | context | false | as FEEL builds it in |
      | context merge | contexts | context | false | as FEEL builds it in |
      | now | `()` | date and time | false | as FEEL builds it in |
      | today | `()` | date | false | as FEEL builds it in |
      ```

  - **Fixture:** built-in-functions-counting-in-words \
    **Holds:** a file containing FEEL's built-in functions, a table headed Function, Takes, Gives, Accepts Items and Does of 104 rows, from date taking from to today taking `()`, its row of count taking a list and giving a string, the description of count containing an escaped pipe, with the rows for min, max, sum, mean, all, any, product, median, stddev and mode declaring that they accept list items as separate arguments \
    **Snippet:**

      ```markdown
      ## Expressions

      ### FEEL

      #### Its Functions

      **Reference Key:** Function, Takes

      | Function | Takes | Gives | Accepts Items | Does |
      | --- | --- | --- | --- | --- |
      | date | from | date | false | as FEEL builds it in |
      | date | year, month, day | date | false | as FEEL builds it in |
      | date and time | date, time | date and time | false | as FEEL builds it in |
      | date and time | from | date and time | false | as FEEL builds it in |
      | time | from | time | false | as FEEL builds it in |
      | time | hour, minute, second, offset? | time | false | as FEEL builds it in |
      | number | from, grouping separator, decimal separator | number | false | as FEEL builds it in |
      | string | from | string | false | as FEEL builds it in |
      | duration | from | duration | false | as FEEL builds it in |
      | years and months duration | from, to | years and months duration | false | as FEEL builds it in |
      | range | from | range | false | as FEEL builds it in |
      | not | negand | boolean | false | as FEEL builds it in |
      | substring | string, start position, length? | string | false | as FEEL builds it in |
      | string length | string | number | false | as FEEL builds it in |
      | upper case | string | string | false | as FEEL builds it in |
      | lower case | string | string | false | as FEEL builds it in |
      | substring before | string, match | string | false | as FEEL builds it in |
      | substring after | string, match | string | false | as FEEL builds it in |
      | replace | input, pattern, replacement, flags? | string | false | as FEEL builds it in |
      | contains | string, match | boolean | false | as FEEL builds it in |
      | starts with | string, match | boolean | false | as FEEL builds it in |
      | ends with | string, match | boolean | false | as FEEL builds it in |
      | matches | input, pattern, flags? | boolean | false | as FEEL builds it in |
      | split | string, delimiter | list | false | as FEEL builds it in |
      | string join | list, delimiter? | string | false | as FEEL builds it in |
      | list contains | list, element | boolean | false | as FEEL builds it in |
      | count | list | string | false | counts items such as cat\|dog |
      | min | list | item | true | as FEEL builds it in |
      | max | list | item | true | as FEEL builds it in |
      | sum | list | number | true | as FEEL builds it in |
      | mean | list | number | true | as FEEL builds it in |
      | all | list | boolean | true | as FEEL builds it in |
      | any | list | boolean | true | as FEEL builds it in |
      | sublist | list, start position, length? | list | false | as FEEL builds it in |
      | append | list, item… | list | false | as FEEL builds it in |
      | concatenate | list… | list | false | as FEEL builds it in |
      | insert before | list, position, newItem | list | false | as FEEL builds it in |
      | remove | list, position | list | false | as FEEL builds it in |
      | list replace | list, position, newItem | list | false | as FEEL builds it in |
      | list replace | list, match, newItem | list | false | as FEEL builds it in |
      | reverse | list | list | false | as FEEL builds it in |
      | index of | list, match | list | false | as FEEL builds it in |
      | union | list… | list | false | as FEEL builds it in |
      | distinct values | list | list | false | as FEEL builds it in |
      | flatten | list | list | false | as FEEL builds it in |
      | product | list | number | true | as FEEL builds it in |
      | median | list | number | true | as FEEL builds it in |
      | stddev | list | number | true | as FEEL builds it in |
      | mode | list | list | true | as FEEL builds it in |
      | decimal | n, scale | number | false | as FEEL builds it in |
      | floor | n, scale? | number | false | as FEEL builds it in |
      | ceiling | n, scale? | number | false | as FEEL builds it in |
      | round up | n, scale | number | false | as FEEL builds it in |
      | round down | n, scale | number | false | as FEEL builds it in |
      | round half up | n, scale | number | false | as FEEL builds it in |
      | round half down | n, scale | number | false | as FEEL builds it in |
      | abs | n | n's type | false | as FEEL builds it in |
      | modulo | dividend, divisor | number | false | as FEEL builds it in |
      | sqrt | number | number | false | as FEEL builds it in |
      | log | number | number | false | as FEEL builds it in |
      | exp | number | number | false | as FEEL builds it in |
      | odd | number | boolean | false | as FEEL builds it in |
      | even | number | boolean | false | as FEEL builds it in |
      | is | value1, value2 | boolean | false | as FEEL builds it in |
      | before | point1, point2 | boolean | false | as FEEL builds it in |
      | before | point, range | boolean | false | as FEEL builds it in |
      | before | range, point | boolean | false | as FEEL builds it in |
      | before | range1, range2 | boolean | false | as FEEL builds it in |
      | after | point1, point2 | boolean | false | as FEEL builds it in |
      | after | point, range | boolean | false | as FEEL builds it in |
      | after | range, point | boolean | false | as FEEL builds it in |
      | after | range1, range2 | boolean | false | as FEEL builds it in |
      | meets | range1, range2 | boolean | false | as FEEL builds it in |
      | met by | range1, range2 | boolean | false | as FEEL builds it in |
      | overlaps | range1, range2 | boolean | false | as FEEL builds it in |
      | overlaps before | range1, range2 | boolean | false | as FEEL builds it in |
      | overlaps after | range1, range2 | boolean | false | as FEEL builds it in |
      | finishes | point, range | boolean | false | as FEEL builds it in |
      | finishes | range1, range2 | boolean | false | as FEEL builds it in |
      | finished by | range, point | boolean | false | as FEEL builds it in |
      | finished by | range1, range2 | boolean | false | as FEEL builds it in |
      | includes | range, point | boolean | false | as FEEL builds it in |
      | includes | range1, range2 | boolean | false | as FEEL builds it in |
      | during | point, range | boolean | false | as FEEL builds it in |
      | during | range1, range2 | boolean | false | as FEEL builds it in |
      | starts | point, range | boolean | false | as FEEL builds it in |
      | starts | range1, range2 | boolean | false | as FEEL builds it in |
      | started by | range, point | boolean | false | as FEEL builds it in |
      | started by | range1, range2 | boolean | false | as FEEL builds it in |
      | coincides | point1, point2 | boolean | false | as FEEL builds it in |
      | coincides | range1, range2 | boolean | false | as FEEL builds it in |
      | day of year | date | number | false | as FEEL builds it in |
      | day of week | date | string | false | as FEEL builds it in |
      | month of year | date | string | false | as FEEL builds it in |
      | week of year | date | number | false | as FEEL builds it in |
      | sort | list, precedes | list | false | as FEEL builds it in |
      | get value | m, key | item | false | as FEEL builds it in |
      | get entries | m | list | false | as FEEL builds it in |
      | context | entries | context | false | as FEEL builds it in |
      | context put | context, key, value | context | false | as FEEL builds it in |
      | context put | context, keys, value | context | false | as FEEL builds it in |
      | context merge | contexts | context | false | as FEEL builds it in |
      | now | `()` | date and time | false | as FEEL builds it in |
      | today | `()` | date | false | as FEEL builds it in |
      ```

  - **Fixture:** calendar-functions-listed-whole \
    **Holds:** a file containing a library's calendar functions, a table headed Function, Takes, Gives, Values, Does and Body of six rows, last day of month, business day?, following business day, preceding business day, adjust and add business days, each body a FEEL expression over its parameters \
    **Snippet:**

      ```markdown
      ## Expressions

      ### FEEL

      #### The Canon's Functions

      ##### Time

      **Reference Key:** Function

      | Function | Takes | Gives | Values | Does | Body |
      |---|---|---|---|---|---|
      | last day of month | day: date | date | none | the day before the first of the next month | `date(if day.month = 12 then day.year + 1 else day.year, if day.month = 12 then 1 else day.month + 1, 1) - @"P1D"` |
      | business day? | day: date, calendar: context<weekend: list<number>, holidays: list<date>> | boolean | none | whether the day falls on neither a weekend day nor a holiday | `not(day.weekday in calendar.weekend) and not(day in calendar.holidays)` |
      | following business day | day: date, calendar: context<weekend: list<number>, holidays: list<date>> | date | none | the earliest business day on or after the day | `min((for i in 0..7 * (count(calendar.holidays) + 1) return day + @"P1D" * i)[business day?(item, calendar)])` |
      | preceding business day | day: date, calendar: context<weekend: list<number>, holidays: list<date>> | date | none | the latest business day on or before the day | `max((for i in 0..7 * (count(calendar.holidays) + 1) return day - @"P1D" * i)[business day?(item, calendar)])` |
      | adjust | day: date, convention: string, calendar: context<weekend: list<number>, holidays: list<date>> | date | `convention`: `"FOLLOWING"`, `"MODFOLLOWING"`, `"PRECEDING"`, `"MODPRECEDING"`, `"NONE"` | the day kept, or moved forward or back to a business day | `if convention = "NONE" then day else if convention = "FOLLOWING" then following business day(day, calendar) else preceding business day(day, calendar)` |
      | add business days | from: date, days: number, calendar: context<weekend: list<number>, holidays: list<date>> | date | none | the business day the count of business days away from the day | `if days = 0 then from else (for i in 1..7 * (abs(days) + count(calendar.holidays) + 1) return from + @"P1D" * i * (if days > 0 then 1 else -1))[business day?(item, calendar)][abs(days)]` |
      ```

  - **Fixture:** calendar-functions-without-adjust \
    **Holds:** a file containing a library's calendar functions, a table headed Function, Takes, Gives, Values, Does and Body of five rows, last day of month, business day?, following business day, preceding business day and add business days, each body a FEEL expression over its parameters \
    **Snippet:**

      ```markdown
      ## Expressions

      ### FEEL

      #### The Canon's Functions

      ##### Time

      **Reference Key:** Function

      | Function | Takes | Gives | Values | Does | Body |
      |---|---|---|---|---|---|
      | last day of month | day: date | date | none | the day before the first of the next month | `date(if day.month = 12 then day.year + 1 else day.year, if day.month = 12 then 1 else day.month + 1, 1) - @"P1D"` |
      | business day? | day: date, calendar: context<weekend: list<number>, holidays: list<date>> | boolean | none | whether the day falls on neither a weekend day nor a holiday | `not(day.weekday in calendar.weekend) and not(day in calendar.holidays)` |
      | following business day | day: date, calendar: context<weekend: list<number>, holidays: list<date>> | date | none | the earliest business day on or after the day | `min((for i in 0..7 * (count(calendar.holidays) + 1) return day + @"P1D" * i)[business day?(item, calendar)])` |
      | preceding business day | day: date, calendar: context<weekend: list<number>, holidays: list<date>> | date | none | the latest business day on or before the day | `max((for i in 0..7 * (count(calendar.holidays) + 1) return day - @"P1D" * i)[business day?(item, calendar)])` |
      | add business days | from: date, days: number, calendar: context<weekend: list<number>, holidays: list<date>> | date | none | the business day the count of business days away from the day | `if days = 0 then from else (for i in 1..7 * (abs(days) + count(calendar.holidays) + 1) return from + @"P1D" * i * (if days > 0 then 1 else -1))[business day?(item, calendar)][abs(days)]` |
      ```

  - **Fixture:** kept-words-shown-only-in-an-example \
    **Holds:** a Names section holding only a fenced example, in which a table with the Reference Key Kept Word lists unless \
    **Snippet:**

      ````markdown
      ## Expressions

      ### FEEL

      #### Names

      ```markdown
      **Reference Key:** Kept Word

      | Kept Word |
      |---|
      | unless |
      ```
      ````

  - **Fixture:** kept-words-listed-with-every-before-else \
    **Holds:** a file containing FEEL's names, its keyed table listing the twenty words a name never opens with, every on line 13 standing before else on line 14 \
    **Snippet:**

      ```markdown
      ## Expressions

      ### FEEL

      #### Names

      **Reference Key:** Kept Word

      | Kept Word |
      |---|
      | and |
      | between |
      | every |
      | else |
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
      ```

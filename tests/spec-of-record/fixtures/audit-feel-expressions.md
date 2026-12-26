## Test Fixtures

**Records:**
  - **Fixture:** bakery-facts-in-scope \
    **Holds:** a bakery's facts with their kinds, as a JSON object: the pickup day a date, the crust a string, and the loaves in stock a number \
    **Snippet:**

      ```json
      {"pickup day": "date", "crust": "string", "loaves in stock": "number"}
      ```

  - **Fixture:** pickup-day-instance-of-date \
    **Holds:** a FEEL expression asking whether the pickup day is an instance of date \
    **Snippet:**

      ```feel
      pickup day instance of date
      ```

  - **Fixture:** pickup-day-instance-of-loaf \
    **Holds:** a FEEL expression asking whether the pickup day is an instance of loaf \
    **Snippet:**

      ```feel
      pickup day instance of loaf
      ```

  - **Fixture:** loaves-in-stock-and-one \
    **Holds:** a FEEL expression adding 1 to the loaves in stock \
    **Snippet:**

      ```feel
      loaves in stock + 1
      ```

  - **Fixture:** in-stock-and-one \
    **Holds:** a FEEL expression adding 1 to a name, in stock, that opens with the word in \
    **Snippet:**

      ```feel
      in stock + 1
      ```

  - **Fixture:** pickup-day-month \
    **Holds:** a FEEL expression naming the month of the pickup day \
    **Snippet:**

      ```feel
      pickup day.month
      ```

  - **Fixture:** pickup-day-hour \
    **Holds:** a FEEL expression naming the hour of the pickup day \
    **Snippet:**

      ```feel
      pickup day.hour
      ```

  - **Fixture:** crust-length \
    **Holds:** a FEEL expression calling string length with the crust \
    **Snippet:**

      ```feel
      string length(crust)
      ```

  - **Fixture:** crust-length-of-two \
    **Holds:** a FEEL expression calling string length with the crust and 2 \
    **Snippet:**

      ```feel
      string length(crust, 2)
      ```

  - **Fixture:** pickup-month-end \
    **Holds:** a FEEL expression calling last day of month with the pickup day \
    **Snippet:**

      ```feel
      last day of month(pickup day)
      ```

  - **Fixture:** pickup-day-two-business-days-on \
    **Holds:** a FEEL expression calling add business days with the pickup day and 2 \
    **Snippet:**

      ```feel
      add business days(pickup day, 2)
      ```

  - **Fixture:** pickup-day-adjusted-sideways \
    **Holds:** a FEEL expression calling adjust with the pickup day, the string SIDEWAYS and a context of a weekend of 6 and 7 and no holidays \
    **Snippet:**

      ```feel
      adjust(pickup day, "SIDEWAYS", {weekend: [6, 7], holidays: []})
      ```

  - **Fixture:** rye-crust-and-loaves-above-five \
    **Holds:** a FEEL expression joining by `and` a test of the crust and a test of the loaves in stock \
    **Snippet:**

      ```feel
      crust = "rye" and loaves in stock > 5
      ```

  - **Fixture:** rye-crust-and-a-list-of-one-yes \
    **Holds:** a FEEL expression joining by `and` a test of the crust and a list holding `true` alone \
    **Snippet:**

      ```feel
      crust = "rye" and [true]
      ```

  - **Fixture:** rye-crust-and-a-range \
    **Holds:** a FEEL expression joining by `and` a test of the crust and a range from 1 to 5 \
    **Snippet:**

      ```feel
      crust = "rye" and [1..5]
      ```

  - **Fixture:** rye-crust-and-a-list-of-loaves \
    **Holds:** a FEEL expression joining by `and` a test of the crust and a list holding the loaves in stock \
    **Snippet:**

      ```feel
      crust = "rye" and [loaves in stock]
      ```

  - **Fixture:** loaves-from-one-to-five-or-above-ten \
    **Holds:** FEEL's unary tests of a number: a range from 1 to 5, or a number above 10 \
    **Snippet:**

      ```feel
      [1..5], > 10
      ```

  - **Fixture:** loaves-from-one-to-five-or-above-nothing \
    **Holds:** a range from 1 to 5, a comma and the sign `>` with nothing after it \
    **Snippet:**

      ```feel
      [1..5], >
      ```

  - **Fixture:** one-to-five-start \
    **Holds:** a FEEL path naming the start of a range from 1 to 5 \
    **Snippet:**

      ```feel
      [1..5].start
      ```

  - **Fixture:** one-to-five-length \
    **Holds:** a FEEL path naming a part, length, of a range from 1 to 5 \
    **Snippet:**

      ```feel
      [1..5].length
      ```

  - **Fixture:** null-and-loaves \
    **Holds:** a FEEL `and` of `null` and a test of the loaves \
    **Snippet:**

      ```feel
      null and loaves in stock > 5
      ```

  - **Fixture:** loaves-or-null-in-parentheses \
    **Holds:** a FEEL `or` of a test of the loaves and `null` within parentheses \
    **Snippet:**

      ```feel
      loaves in stock > 5 or (null)
      ```

  - **Fixture:** not-null \
    **Holds:** FEEL's `not` given `null` \
    **Snippet:**

      ```feel
      not(null)
      ```

  - **Fixture:** if-null \
    **Holds:** a FEEL choice between two numbers whose condition is `null` \
    **Snippet:**

      ```feel
      if null then 1 else 2
      ```

  - **Fixture:** some-loaf-satisfies-null \
    **Holds:** a FEEL quantifier over two numbers whose test is `null` \
    **Snippet:**

      ```feel
      some n in [1, 2] satisfies null
      ```

  - **Fixture:** loaves-equal-to-null \
    **Holds:** a FEEL `and` of two tests, the first of the loaves against `null` \
    **Snippet:**

      ```feel
      loaves in stock = null and loaves in stock > 5
      ```

  - **Fixture:** loaves-in-stock-within-a-loop-of-loaves \
    **Holds:** a FEEL expression whose loop binds the name loaves, and whose result names the loaves in stock, a longer name opening with it, and then loaves \
    **Snippet:**

      ```feel
      for loaves in [1, 2] return loaves in stock * loaves
      ```

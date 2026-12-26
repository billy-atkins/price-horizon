## Test Fixtures

**Records:**
  - **Fixture:** garden-forms-defining-and-construct \
    **Holds:** a file titled Garden Forms whose section Defining Constructs holds a table of fields, headed Field, Required, Default Value, Values and Holds, of three rows: Modifier, false, none, "Abstract", "Interface"; Extends, where it is neither `§ Constructs § Construct` nor an interface, or is an interface extending interfaces, empty, text; and Implements, false, none, text; and whose section Constructs holds a subsection Construct, with a sentence, a Modifier field of Abstract and a Column | Holds table of five rows, `Field`, `Required`, `Default Value`, `Values` and `Holds`, and, after them, a table of fields of one row, Why, false, none, text \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Defining Constructs

      The fields a form of the garden's gives itself:

      | Field | Required | Default Value | Values | Holds |
      |---|---|---|---|---|
      | Modifier | false | none | "Abstract", "Interface" | the kind of form it is |
      | Extends | where it is neither `§ Constructs § Construct` nor an interface, or is an interface extending interfaces | | text | the form it builds on |
      | Implements | false | none | text | the interfaces it takes |

      ## Constructs

      ### Construct

      The root every form of the garden's builds on.

      **Modifier:** Abstract

      A table of fields takes these columns:

      | Column | Holds |
      |---|---|
      | `Field` | the field's key |
      | `Required` | whether a bed must give it |
      | `Default Value` | what it holds where a bed gives none |
      | `Values` | what it may hold |
      | `Holds` | what it says of the bed |

      Each form of the garden's may hold this field:

      | Field | Required | Default Value | Values | Holds |
      |---|---|---|---|---|
      | Why | false | none | text | why the form holds as a whole |
      ```

  - **Fixture:** garden-forms-implements-required \
    **Holds:** a file titled Garden Forms whose section Defining Constructs holds a table of fields, headed Field, Required, Default Value, Values and Holds, of three rows, Modifier, Extends and Implements, the Implements row on line 11 holding Required true and its Default Value empty; and whose section Constructs holds a subsection Construct, with a Modifier field of Abstract \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Defining Constructs

      The fields a form of the garden's gives itself:

      | Field | Required | Default Value | Values | Holds |
      |---|---|---|---|---|
      | Modifier | false | none | "Abstract", "Interface" | the kind of form it is |
      | Extends | where it is neither `§ Constructs § Construct` nor an interface, or is an interface extending interfaces | | text | the form it builds on |
      | Implements | true | | text | the interfaces it takes |

      ## Constructs

      ### Construct

      **Modifier:** Abstract
      ```

  - **Fixture:** garden-forms-construct-without-a-modifier \
    **Holds:** a file titled Garden Forms whose section Defining Constructs holds a table of fields, headed Field, Required, Default Value, Values and Holds, of three rows: Modifier, false, none, "Abstract", "Interface"; Extends, where it is neither `§ Constructs § Construct` nor an interface, or is an interface extending interfaces, empty, text; and Implements, false, none, text; and whose section Constructs holds a subsection Construct, headed on line 15, with a sentence and no field \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Defining Constructs

      The fields a form of the garden's gives itself:

      | Field | Required | Default Value | Values | Holds |
      |---|---|---|---|---|
      | Modifier | false | none | "Abstract", "Interface" | the kind of form it is |
      | Extends | where it is neither `§ Constructs § Construct` nor an interface, or is an interface extending interfaces | | text | the form it builds on |
      | Implements | false | none | text | the interfaces it takes |

      ## Constructs

      ### Construct

      The root every form of the garden's builds on.
      ```

  - **Fixture:** garden-forms-construct-columns-without-holds \
    **Holds:** a file titled Garden Forms whose section Constructs holds a subsection Construct, with a sentence, a Modifier field of Abstract and, on line 11, a Column | Holds table of four rows, `Field`, `Required`, `Default Value` and `Values`, and, after them, a table of fields of one row, Why, false, none, text \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Constructs

      ### Construct

      The root every form of the garden's builds on.

      **Modifier:** Abstract

      | Column | Holds |
      |---|---|
      | `Field` | the field's key |
      | `Required` | whether a bed must give it |
      | `Default Value` | what it holds where a bed gives none |
      | `Values` | what it may hold |

      | Field | Required | Default Value | Values | Holds |
      |---|---|---|---|---|
      | Why | false | none | text | why the form holds as a whole |
      ```

  - **Fixture:** garden-forms-implements-values-in-words \
    **Holds:** a file titled Garden Forms whose section Defining Constructs holds a table of fields of three rows, Modifier, Extends and Implements, the Implements row on line 11 holding Values the names of some beds; and whose section Constructs holds a subsection Construct, with a Modifier field of Abstract and a Column | Holds table of five rows, `Field`, `Required`, `Default Value`, `Values` and `Holds`, and, after them, a table of fields of one row, Why, false, none, text \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Defining Constructs

      The fields a form of the garden's gives itself:

      | Field | Required | Default Value | Values | Holds |
      |---|---|---|---|---|
      | Modifier | false | none | "Abstract", "Interface" | the kind of form it is |
      | Extends | where it is neither `§ Constructs § Construct` nor an interface, or is an interface extending interfaces | | text | the form it builds on |
      | Implements | false | none | the names of some beds | the interfaces it takes |

      ## Constructs

      ### Construct

      **Modifier:** Abstract

      | Column | Holds |
      |---|---|
      | `Field` | the field's key |
      | `Required` | whether a bed must give it |
      | `Default Value` | what it holds where a bed gives none |
      | `Values` | what it may hold |
      | `Holds` | what it says of the bed |

      | Field | Required | Default Value | Values | Holds |
      |---|---|---|---|---|
      | Why | false | none | text | why the form holds as a whole |
      ```

  - **Fixture:** garden-forms-declared-construct \
    **Holds:** a file titled Garden Forms whose section Constructs holds a subsection Declared Construct, with a sentence, a Modifier field of Interface and a table of members, headed Field, Specified By, Required, Default Value, Values and Holds, of two rows: Construct, Instance, true, empty, text; and Extends, Instance, false, none, text \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Constructs

      ### Declared Construct

      What a form of the garden's naming itself shares.

      **Modifier:** Interface

      | Field | Specified By | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Construct | Instance | true | | text | the form a bed is |
      | Extends | Instance | false | none | text | the bed's form it builds on |
      ```

  - **Fixture:** garden-forms-declared-construct-extends-required \
    **Holds:** a file titled Garden Forms whose section Constructs holds a subsection Declared Construct, with a sentence, a Modifier field of Interface and a table of members of two rows, Construct, Instance, true, empty, text, and, on line 14, Extends, Instance, true, empty, text \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Constructs

      ### Declared Construct

      What a form of the garden's naming itself shares.

      **Modifier:** Interface

      | Field | Specified By | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Construct | Instance | true | | text | the form a bed is |
      | Extends | Instance | true | | text | the bed's form it builds on |
      ```

  - **Fixture:** garden-forms-declared-construct-extends-by-definition \
    **Holds:** a file titled Garden Forms whose section Constructs holds a subsection Declared Construct, with a sentence, a Modifier field of Interface and a table of members of two rows, Construct, Instance, true, empty, text, and Extends, Definition, false, none, text \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Constructs

      ### Declared Construct

      What a form of the garden's naming itself shares.

      **Modifier:** Interface

      | Field | Specified By | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Construct | Instance | true | | text | the form a bed is |
      | Extends | Definition | false | none | text | the bed's form it builds on |
      ```

  - **Fixture:** garden-forms-ordered-construct \
    **Holds:** a file titled Garden Forms whose section Constructs holds a subsection Ordered Construct, with a Modifier field of Interface and a table of members, headed Field, Specified By, Required, Default Value, Values and Holds, of one row: Order, Instance, where the construct leaves open the order it takes its inputs or gives its results in, empty, text \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Constructs

      ### Ordered Construct

      **Modifier:** Interface

      | Field | Specified By | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Order | Instance | where the construct leaves open the order it takes its inputs or gives its results in | | text | the order the beds are taken in |
      ```

  - **Fixture:** garden-forms-ordered-construct-order-optional \
    **Holds:** a file titled Garden Forms whose section Constructs holds a subsection Ordered Construct, with a sentence, a Modifier field of Interface and a table of members of one row, on line 13: Order, Instance, false, any, text \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Constructs

      ### Ordered Construct

      What a form of the garden's shares whose result could turn on the order the beds are taken in.

      **Modifier:** Interface

      | Field | Specified By | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Order | Instance | false | any | text | the order the beds are taken in |
      ```

  - **Fixture:** garden-forms-configured-construct \
    **Holds:** a file titled Garden Forms whose section Constructs holds a subsection Configured Construct, with a Modifier field of Interface and a table of members, headed Field, Specified By, Required, Default Value, Values and Holds, of one row: Held In, Instance, false, none, text \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Constructs

      ### Configured Construct

      **Modifier:** Interface

      | Field | Specified By | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Held In | Instance | false | none | text | the facts the gardeners keep the rows in |
      ```

  - **Fixture:** garden-forms-configured-construct-held-in-required \
    **Holds:** a file titled Garden Forms whose section Constructs holds a subsection Configured Construct, with a sentence, a Modifier field of Interface and a table of members of one row, on line 13: Held In, Instance, true, empty, text \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Constructs

      ### Configured Construct

      What a form of the garden's shares whose rows the gardeners keep as data.

      **Modifier:** Interface

      | Field | Specified By | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Held In | Instance | true | | text | the facts the gardeners keep the rows in |
      ```

  - **Fixture:** garden-forms-decision-table-fields \
    **Holds:** a file titled Garden Forms whose section Constructs holds a subsection Decision Table, with a table of fields, headed Field, Required, Default Value, Values and Holds, of eight rows: Hit Policy, false, Unique, `§ Constructs § Decision Table`; Reads, false, none, text; Conditions, true, empty, text; Computed, false, none, text; Annotations, false, none, text; Input Values, false, none, text; Output Values, where its hit policy is Priority or Output order, empty, text; and Default Output, false, none, text \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Constructs

      ### Decision Table

      | Field | Required | Default Value | Values | Holds |
      |---|---|---|---|---|
      | Hit Policy | false | Unique | `§ Constructs § Decision Table` | which matching rows give a bed its outcome |
      | Reads | false | none | text | the facts it reads from elsewhere |
      | Conditions | true | | text | the columns it tests a bed by |
      | Computed | false | none | text | the outcome columns it works out |
      | Annotations | false | none | text | the columns that only describe a row |
      | Input Values | false | none | text | the values each condition may take |
      | Output Values | where its hit policy is Priority or Output order | | text | the outcomes in their rank |
      | Default Output | false | none | text | what a bed no row matches is given |
      ```

  - **Fixture:** garden-forms-decision-table-hit-policy-first \
    **Holds:** a file titled Garden Forms whose section Constructs holds a subsection Decision Table, with a sentence and a table of fields of eight rows, Hit Policy, Reads, Conditions, Computed, Annotations, Input Values, Output Values and Default Output, the Hit Policy row on line 11 holding Default Value First \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Constructs

      ### Decision Table

      A table deciding what a garden bed is given.

      | Field | Required | Default Value | Values | Holds |
      |---|---|---|---|---|
      | Hit Policy | false | First | `§ Constructs § Decision Table` | which matching rows give a bed its outcome |
      | Reads | false | none | text | the facts it reads from elsewhere |
      | Conditions | true | | text | the columns it tests a bed by |
      | Computed | false | none | text | the outcome columns it works out |
      | Annotations | false | none | text | the columns that only describe a row |
      | Input Values | false | none | text | the values each condition may take |
      | Output Values | where its hit policy is Priority or Output order | | text | the outcomes in their rank |
      | Default Output | false | none | text | what a bed no row matches is given |
      ```

  - **Fixture:** garden-forms-tabular-columns \
    **Holds:** a file titled Garden Forms whose section Constructs holds six subsections: Tabular Construct, with a table of fields of one row, Table Name, where the definition names the table, the key requires a distinguishing name, or the author chooses a name for a Basic Table, empty, text, and after it a Column | Holds table of the one row `Why`; State Machine, with three Column | Holds tables, of the rows `State`, `Description`, `Initial` and `Terminal`, of the rows `Name`, `From`, `To`, `Trigger`, `Guard` and `Effect`, and of the rows `Member` and `Class`; DAG, with one Column | Holds table of the rows `Task`, `Work`, `Depends On`, `Guard`, `Timeout` and `Tolerated`; Algorithm, with one of the rows `Step`, `Action` and `Terminates`; Constraint, with one of the rows `Name`, `Constraint`, `Applies To` and `Enforced By`; and Decision Table, with one of the row `Name` and three rows naming a kind of column in words \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Constructs

      ### Tabular Construct

      | Field | Required | Default Value | Values | Holds |
      |---|---|---|---|---|
      | Table Name | where the definition names the table, the key requires a distinguishing name, or the author chooses a name for a Basic Table | | text | the table's name |

      | Column | Holds |
      |---|---|
      | `Why` | why its row holds |

      ### State Machine

      | Column | Holds |
      |---|---|
      | `State` | a season of the bed |
      | `Description` | what the bed holds in it |
      | `Initial` | whether a bed starts in it |
      | `Terminal` | whether a bed ends in it |

      | Column | Holds |
      |---|---|
      | `Name` | the move's name |
      | `From` | the season it leaves |
      | `To` | the season it reaches |
      | `Trigger` | what moves the bed |
      | `Guard` | what must hold first |
      | `Effect` | what the move does |

      | Column | Holds |
      |---|---|
      | `Member` | a trigger |
      | `Class` | its kind |

      ### DAG

      | Column | Holds |
      |---|---|
      | `Task` | the job |
      | `Work` | what is done |
      | `Depends On` | the jobs before it |
      | `Guard` | what must hold first |
      | `Timeout` | how long it may take |
      | `Tolerated` | whether its failure is let pass |

      ### Algorithm

      | Column | Holds |
      |---|---|
      | `Step` | the step's number |
      | `Action` | what is done |
      | `Terminates` | why a loop ends |

      ### Constraint

      | Column | Holds |
      |---|---|
      | `Name` | the rule's name |
      | `Constraint` | the rule |
      | `Applies To` | when it holds |
      | `Enforced By` | what keeps it |

      ### Decision Table

      | Column | Holds |
      |---|---|
      | `Name` | the row's name |
      | a condition | what it tests |
      | an outcome | what a bed is given |
      | an annotation | what describes the row |
      ```

  - **Fixture:** garden-forms-tabular-columns-decision-table-unnamed \
    **Holds:** a file titled Garden Forms whose section Constructs holds six subsections: Tabular Construct, with a table of fields of one row, Table Name, where the definition names the table, the key requires a distinguishing name, or the author chooses a name for a Basic Table, empty, text, and after it a Column | Holds table of the one row `Why`; State Machine, with three Column | Holds tables, of the rows `State`, `Description`, `Initial` and `Terminal`, of the rows `Name`, `From`, `To`, `Trigger`, `Guard` and `Effect`, and of the rows `Member` and `Class`; DAG, with one Column | Holds table of the rows `Task`, `Work`, `Depends On`, `Guard`, `Timeout` and `Tolerated`; Algorithm, with one of the rows `Step`, `Action` and `Terminates`; Constraint, with one of the rows `Name`, `Constraint`, `Applies To` and `Enforced By`; and Decision Table, with one, headed on line 86, of no `Name` row, only three rows naming a kind of column in words \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Constructs

      ### Tabular Construct

      The rows and columns every tabular form of the garden's takes.

      | Field | Required | Default Value | Values | Holds |
      |---|---|---|---|---|
      | Table Name | where the definition names the table, the key requires a distinguishing name, or the author chooses a name for a Basic Table | | text | the table's name |

      A row's why takes this column, closing a table:

      | Column | Holds |
      |---|---|
      | `Why` | why its row holds |

      ### State Machine

      The seasons a bed passes through.

      | Column | Holds |
      |---|---|
      | `State` | a season of the bed |
      | `Description` | what the bed holds in it |
      | `Initial` | whether a bed starts in it |
      | `Terminal` | whether a bed ends in it |

      Its moves:

      | Column | Holds |
      |---|---|
      | `Name` | the move's name |
      | `From` | the season it leaves |
      | `To` | the season it reaches |
      | `Trigger` | what moves the bed |
      | `Guard` | what must hold first |
      | `Effect` | what the move does |

      Its kinds of trigger:

      | Column | Holds |
      |---|---|
      | `Member` | a trigger |
      | `Class` | its kind |

      ### DAG

      The jobs of a planting day.

      | Column | Holds |
      |---|---|
      | `Task` | the job |
      | `Work` | what is done |
      | `Depends On` | the jobs before it |
      | `Guard` | what must hold first |
      | `Timeout` | how long it may take |
      | `Tolerated` | whether its failure is let pass |

      ### Algorithm

      The steps of pruning a hedge.

      | Column | Holds |
      |---|---|
      | `Step` | the step's number |
      | `Action` | what is done |
      | `Terminates` | why a loop ends |

      ### Constraint

      A rule every bed keeps.

      | Column | Holds |
      |---|---|
      | `Name` | the rule's name |
      | `Constraint` | the rule |
      | `Applies To` | when it holds |
      | `Enforced By` | what keeps it |

      ### Decision Table

      A table deciding what a bed is given.

      | Column | Holds |
      |---|---|
      | a condition | what it tests |
      | an outcome | what a bed is given |
      | an annotation | what describes the row |
      ```

  - **Fixture:** garden-forms-tabular-columns-why-named-note \
    **Holds:** a file titled Garden Forms whose section Constructs holds six subsections: Tabular Construct, with a table of fields of one row, Table Name, where the definition names the table, the key requires a distinguishing name, or the author chooses a name for a Basic Table, empty, text, and after it, headed on line 15, a Column | Holds table of the one row `Note`; State Machine, with three Column | Holds tables, of the rows `State`, `Description`, `Initial` and `Terminal`, of the rows `Name`, `From`, `To`, `Trigger`, `Guard` and `Effect`, and of the rows `Member` and `Class`; DAG, with one Column | Holds table of the rows `Task`, `Work`, `Depends On`, `Guard`, `Timeout` and `Tolerated`; Algorithm, with one of the rows `Step`, `Action` and `Terminates`; Constraint, with one of the rows `Name`, `Constraint`, `Applies To` and `Enforced By`; and Decision Table, with one of the row `Name` and three rows naming a kind of column in words \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Constructs

      ### Tabular Construct

      The rows and columns every tabular form of the garden's takes.

      | Field | Required | Default Value | Values | Holds |
      |---|---|---|---|---|
      | Table Name | where the definition names the table, the key requires a distinguishing name, or the author chooses a name for a Basic Table | | text | the table's name |

      A row's why takes this column, closing a table:

      | Column | Holds |
      |---|---|
      | `Note` | what is said of its row |

      ### State Machine

      | Column | Holds |
      |---|---|
      | `State` | a season of the bed |
      | `Description` | what the bed holds in it |
      | `Initial` | whether a bed starts in it |
      | `Terminal` | whether a bed ends in it |

      | Column | Holds |
      |---|---|
      | `Name` | the move's name |
      | `From` | the season it leaves |
      | `To` | the season it reaches |
      | `Trigger` | what moves the bed |
      | `Guard` | what must hold first |
      | `Effect` | what the move does |

      | Column | Holds |
      |---|---|
      | `Member` | a trigger |
      | `Class` | its kind |

      ### DAG

      | Column | Holds |
      |---|---|
      | `Task` | the job |
      | `Work` | what is done |
      | `Depends On` | the jobs before it |
      | `Guard` | what must hold first |
      | `Timeout` | how long it may take |
      | `Tolerated` | whether its failure is let pass |

      ### Algorithm

      | Column | Holds |
      |---|---|
      | `Step` | the step's number |
      | `Action` | what is done |
      | `Terminates` | why a loop ends |

      ### Constraint

      | Column | Holds |
      |---|---|
      | `Name` | the rule's name |
      | `Constraint` | the rule |
      | `Applies To` | when it holds |
      | `Enforced By` | what keeps it |

      ### Decision Table

      | Column | Holds |
      |---|---|
      | `Name` | the row's name |
      | a condition | what it tests |
      | an outcome | what a bed is given |
      | an annotation | what describes the row |
      ```

  - **Fixture:** garden-bed-watering-why-after-its-fields \
    **Holds:** a file titled Beds of one section, Bed Watering, declaring a Decision Table on line 7 whose Conditions name soil, whose Annotations name Such As and Why, and whose Why field follows them both; its table headed soil, water, Such As and Why, the Why annotation closing it, of two rows, clay and sand, the clay row's Why cell blank \
    **Snippet:**

      ```markdown
      # Beds

      ## Bed Watering

      How much water a bed is given, by its soil.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil \
      **Annotations:** Such As, Why \
      **Why:** A bed is watered by what its soil holds, never by what is planted in it.

      | soil | water | Such As | Why |
      |---|---|---|---|
      | clay | light | a heavy soil | |
      | sand | heavy | a light soil | sand drains in a day |
      ```

  - **Fixture:** garden-bed-watering-why-before-its-fields \
    **Holds:** a file titled Beds of one section, Bed Watering, declaring a Decision Table on line 7 whose Why field stands before its Conditions and its Annotations; its table headed soil, water, Such As and Why, of two rows \
    **Snippet:**

      ```markdown
      # Beds

      ## Bed Watering

      How much water a bed is given, by its soil.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Why:** A bed is watered by what its soil holds, never by what is planted in it. \
      **Conditions:** soil \
      **Annotations:** Such As, Why

      | soil | water | Such As | Why |
      |---|---|---|---|
      | clay | light | a heavy soil | |
      | sand | heavy | a light soil | sand drains in a day |
      ```

  - **Fixture:** garden-bed-watering-why-annotation-before-another \
    **Holds:** a file titled Beds of one section, Bed Watering, declaring a Decision Table whose Annotations name Why and Such As, its table, headed on line 11, soil, water, Why and Such As, the Why annotation standing before Such As, of two rows \
    **Snippet:**

      ```markdown
      # Beds

      ## Bed Watering

      How much water a bed is given, by its soil.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Conditions:** soil \
      **Annotations:** Why, Such As

      | soil | water | Why | Such As |
      |---|---|---|---|
      | clay | light | | a heavy soil |
      | sand | heavy | sand drains in a day | a light soil |
      ```

  - **Fixture:** allotment-rules-with-a-why-column \
    **Holds:** a file on a garden's allotments: an Algorithm letting a plot to a tenant, a Constraint of two rules whose table closes with a Why column, the second rule's Why cell blank, and a Facts section declaring the plots, the plot let and its tenant \
    **Snippet:**

      ```markdown
      ## Plot Letting

      A plot let to a tenant on the waiting list.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - plot
        - tenant

      **Output:**
        - plot

      **Runs When:** a plot falls vacant

      | Step | Action |
      |---|---|
      | 1 | Set plot.tenant to tenant |
      | 2 | End |

      ## Allotment Rules

      What holds of the garden's plots as they are let.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Constraint`

      | Constraint | Applies To | Enforced By | Why |
      |---|---|---|---|
      | every p in plots satisfies p.size <= 250 | always | `§ Plot Letting [Step: 1]` | a plot larger than 250 square metres cannot be worked by one tenant |
      | plot.tenant = tenant | after `§ Plot Letting` | `§ Plot Letting [Step: 1]` | |

      ## Facts

      **Records:**
        - **Name:** plots \
          **Type:** list<context<size: number, tenant: string>> \
          **Means:** the garden's plots, each with its size and its tenant

        - **Name:** plot \
          **Type:** context<size: number, tenant: string> \
          **Means:** the plot being let, with its size and its tenant

        - **Name:** tenant \
          **Type:** string \
          **Means:** the tenant the plot is let to
      ```

  - **Fixture:** allotment-rules-with-a-why-column-and-an-unfinished-rule \
    **Holds:** a file on a garden's allotments: an Algorithm letting a plot to a tenant, a Constraint whose table closes with a Why column, of three rules: one on line 28 with nothing after its `<=`, one on line 29 naming rainfall, a fact it does not read, and one on line 30 applying weekly, neither `always` nor `after` or `before` a citation; and a Facts section declaring the plots, the plot let and its tenant \
    **Snippet:**

      ```markdown
      ## Plot Letting

      A plot let to a tenant on the waiting list.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - plot
        - tenant

      **Output:**
        - plot

      **Runs When:** a plot falls vacant

      | Step | Action |
      |---|---|
      | 1 | Set plot.tenant to tenant |
      | 2 | End |

      ## Allotment Rules

      What holds of the garden's plots as they are let.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Constraint`

      | Constraint | Applies To | Enforced By | Why |
      |---|---|---|---|
      | every p in plots satisfies p.size <= | always | `§ Plot Letting [Step: 1]` | a plot must be workable |
      | rainfall > 0 | always | `§ Plot Letting [Step: 1]` | |
      | plot.tenant = tenant | weekly | `§ Plot Letting [Step: 1]` | |

      ## Facts

      **Records:**
        - **Name:** plots \
          **Type:** list<context<size: number, tenant: string>> \
          **Means:** the garden's plots, each with its size and its tenant

        - **Name:** plot \
          **Type:** context<size: number, tenant: string> \
          **Means:** the plot being let, with its size and its tenant

        - **Name:** tenant \
          **Type:** string \
          **Means:** the tenant the plot is let to
      ```

  - **Fixture:** allotment-rules-with-a-why-column-before-another \
    **Holds:** a file on a garden's allotments: an Algorithm letting a plot to a tenant, a Constraint whose table, headed on line 26, takes the columns Constraint, Applies To, Why and Enforced By, its Why column standing before Enforced By; and a Facts section declaring the plots, the plot let and its tenant \
    **Snippet:**

      ```markdown
      ## Plot Letting

      A plot let to a tenant on the waiting list.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
      **Inputs:**
        - plot
        - tenant

      **Output:**
        - plot

      **Runs When:** a plot falls vacant

      | Step | Action |
      |---|---|
      | 1 | Set plot.tenant to tenant |
      | 2 | End |

      ## Allotment Rules

      What holds of the garden's plots as they are let.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Constraint`

      | Constraint | Applies To | Why | Enforced By |
      |---|---|---|---|
      | every p in plots satisfies p.size <= 250 | always | a plot must be workable | `§ Plot Letting [Step: 1]` |

      ## Facts

      **Records:**
        - **Name:** plots \
          **Type:** list<context<size: number, tenant: string>> \
          **Means:** the garden's plots, each with its size and its tenant

        - **Name:** plot \
          **Type:** context<size: number, tenant: string> \
          **Means:** the plot being let, with its size and its tenant

        - **Name:** tenant \
          **Type:** string \
          **Means:** the tenant the plot is let to
      ```

  - **Fixture:** bed-season-with-why-columns \
    **Holds:** a file titled Beds of one section, Bed Season, declaring a State Machine whose Transitions table closes with a Why column, two of its cells blank, and whose Trigger Classes table, headed on line 26, takes the columns Member, Class and Why \
    **Snippet:**

      ```markdown
      # Beds

      ## Bed Season

      The seasons a bed passes through, from dug to cleared.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | dug | turned over, not yet sown | true | false |
      | sown | sown, its crop growing | false | false |
      | cleared | its crop lifted | false | true |

      **Table Name:** Transitions

      | From | To | Trigger | Why |
      |---|---|---|---|
      | dug | sown | a gardener sows it | |
      | sown | cleared | the crop is lifted | a bed is cleared only once nothing grows in it |
      | dug | cleared | the season ends | |

      **Table Name:** Trigger Classes

      | Member | Class | Why |
      |---|---|---|
      | the frost comes | the season ends | a frost kills what grows |
      ```

  - **Fixture:** bed-season-with-a-why-column-transitions \
    **Holds:** a file titled Beds of one section, Bed Season, declaring a State Machine whose Transitions table closes with a Why column, two of its cells blank, and which holds no Trigger Classes table \
    **Snippet:**

      ```markdown
      # Beds

      ## Bed Season

      The seasons a bed passes through, from dug to cleared.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
      **Table Name:** States

      | State | Description | Initial | Terminal |
      |---|---|---|---|
      | dug | turned over, not yet sown | true | false |
      | sown | sown, its crop growing | false | false |
      | cleared | its crop lifted | false | true |

      **Table Name:** Transitions

      | From | To | Trigger | Why |
      |---|---|---|---|
      | dug | sown | a gardener sows it | |
      | sown | cleared | the crop is lifted | a bed is cleared only once nothing grows in it |
      | dug | cleared | the season ends | |
      ```

  - **Fixture:** bed-waterings-held-with-a-why \
    **Holds:** a file titled Watering of two sections: Facts, a Records list of one fact, bed waterings, of Type list<context<soil: string, water: string, Why: string>>; and Watering Need, declaring a Decision Table whose Held In names bed waterings, whose Annotations name Why, and whose table is headed soil, water and Why, of two rows \
    **Snippet:**

      ```markdown
      # Watering

      ## Facts

      **Records:**
        - **Name:** bed waterings \
          **Type:** list<context<soil: string, water: string, Why: string>> \
          **Means:** the watering each kind of bed is given, as the gardeners set it

      ## Watering Need

      How much water a garden bed is given, the gardeners setting each row.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Held In:**
        - bed waterings: `§ Facts [Name: bed waterings]`

      **Conditions:** soil \
      **Annotations:** Why \
      **Input Values:**
        - soil: "clay", "sand"

      | soil | water | Why |
      |---|---|---|
      | clay | light | |
      | sand | heavy | sand drains in a day |
      ```

  - **Fixture:** bed-waterings-held-without-a-why \
    **Holds:** a file titled Watering of two sections: Facts, a Records list of one fact, bed waterings, of Type list<context<soil: string, water: string>>; and Watering Need, declaring a Decision Table on line 14 whose Held In names bed waterings, whose Annotations name Why, and whose table is headed soil, water and Why, of two rows, the context holding no Why entry \
    **Snippet:**

      ```markdown
      # Watering

      ## Facts

      **Records:**
        - **Name:** bed waterings \
          **Type:** list<context<soil: string, water: string>> \
          **Means:** the watering each kind of bed is given, as the gardeners set it

      ## Watering Need

      How much water a garden bed is given, the gardeners setting each row.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
      **Held In:**
        - bed waterings: `§ Facts [Name: bed waterings]`

      **Conditions:** soil \
      **Annotations:** Why \
      **Input Values:**
        - soil: "clay", "sand"

      | soil | water | Why |
      |---|---|---|
      | clay | light | |
      | sand | heavy | sand drains in a day |
      ```

  - **Fixture:** visiting-boats-table-with-a-why \
    **Holds:** a Markdown file on boats of one section, Visiting Boats, holding a table opened by a Reference Key of Boat, a Required of Length and a Why line after them, its columns Boat and Length, and two rows, Curlew and Tern, each giving a length \
    **Snippet:**

      ```markdown
      # Boats

      ## Visiting Boats

      **Reference Key:** Boat \
      **Required:** Length \
      **Why:** A berth is let by a boat's length, so every boat gives one.

      | Boat | Length |
      |---|---|
      | Curlew | 9 m |
      | Tern | 7 m |
      ```

  - **Fixture:** visiting-boats-table-with-a-why-naming-curlew-twice \
    **Holds:** a Markdown file on boats of one section, Visiting Boats, holding a table opened by a Reference Key of Boat, a Required of Length and a Why line after them, its columns Boat and Length, and two rows, on lines 11 and 12, both naming Curlew \
    **Snippet:**

      ```markdown
      # Boats

      ## Visiting Boats

      **Reference Key:** Boat \
      **Required:** Length \
      **Why:** A berth is let by a boat's length, so every boat gives one.

      | Boat | Length |
      |---|---|
      | Curlew | 9 m |
      | Curlew | 7 m |
      ```

  - **Fixture:** harborml-mapping-with-a-why \
    **Holds:** a Markdown file on tide records of one section, HarborML, holding a table opened by a Table Name of HarborML Elements, a Reference Key of HarborML, a Required of Section and Treatment and a Why line last, its columns HarborML, Section, Treatment, Departs For and Why, and two rows: tide, whose Treatment is the same, and berth, whose Treatment differs, departing for the canon's form with a Why \
    **Snippet:**

      ```markdown
      # Tide Records

      ## HarborML

      **Table Name:** HarborML Elements \
      **Reference Key:** HarborML \
      **Required:** Section, Treatment \
      **Why:** The harbour's records follow HarborML, so a visiting crew reads them as at home.

      | HarborML | Section | Treatment | Departs For | Why |
      |---|---|---|---|---|
      | tide | High Water | the same | | |
      | berth | Berths | differs: a berth is named, not numbered | the canon's form | a name reads plainly to a visitor |
      ```

  - **Fixture:** garden-forms-a-table-extending-a-form \
    **Holds:** a file titled Garden Forms whose section Constructs holds two subsections: Construct, of Modifier Abstract, and after it Tabular Construct, of Modifier Abstract, extending Construct \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Constructs

      ### Construct

      The root every form of the garden's builds on.

      **Modifier:** Abstract

      ### Tabular Construct

      A form of the garden's written in a table.

      **Modifier:** Abstract \
      **Extends:** `§ Constructs § Construct`
      ```

  - **Fixture:** garden-forms-a-table-extending-nothing \
    **Holds:** a file titled Garden Forms whose section Constructs holds two subsections: Construct, of Modifier Abstract, and after it Tabular Construct, of Modifier Abstract and no Extends \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Constructs

      ### Construct

      The root every form of the garden's builds on.

      **Modifier:** Abstract

      ### Tabular Construct

      **Modifier:** Abstract
      ```

  - **Fixture:** garden-forms-a-table-of-another-modifier \
    **Holds:** a file titled Garden Forms whose section Constructs holds two subsections: Construct, of Modifier Abstract, and after it Tabular Construct, of Modifier Partial \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Constructs

      ### Construct

      The root every form of the garden's builds on.

      **Modifier:** Abstract

      ### Tabular Construct

      **Modifier:** Partial \
      **Extends:** `§ Constructs § Construct`
      ```

  - **Fixture:** watering-rules-under-a-bare-construct-name \
    **Holds:** a file titled Watering of one section, Watering Rules, declaring a Constraint by its bare name \
    **Snippet:**

      ```markdown
      # Watering

      ## Watering Rules

      What holds of every bed watered.

      **Construct:** Constraint

      | Constraint | Applies To | Enforced By |
      |---|---|---|
      | 1 < 2 | always | nothing: a sum |
      ```

  - **Fixture:** watering-rules-under-an-abstract-definition \
    **Holds:** a file titled Watering of one section, Watering Rules, holding a table of one constraint, its Construct field citing the definition of the Tabular Construct \
    **Snippet:**

      ```markdown
      # Watering

      ## Watering Rules

      What holds of every bed watered.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Tabular Construct`

      | Constraint | Applies To | Enforced By |
      |---|---|---|
      | 1 < 2 | always | nothing: a sum |
      ```

  - **Fixture:** watering-rules-under-a-cited-definition \
    **Holds:** a file titled Watering of one section, Watering Rules, holding a table of one constraint, its Construct field citing the definition of the Constraint \
    **Snippet:**

      ```markdown
      # Watering

      ## Watering Rules

      What holds of every bed watered.

      **Construct:** `specs/methodology/modeling-constructs.md § Constructs § Constraint`

      | Constraint | Applies To | Enforced By |
      |---|---|---|
      | 1 < 2 | always | nothing: a sum |
      ```

  - **Fixture:** garden-forms-an-interface-repeating-a-member \
    **Holds:** a file titled Garden Forms whose section Constructs holds three subsections: Construct, of Modifier Abstract; Declared Construct, an interface whose table of members holds Construct and Extends; and Ordered Construct, an interface extending Declared Construct whose table of members holds Order and Extends \
    **Snippet:**

      ```markdown
      # Garden Forms

      ## Constructs

      ### Construct

      The root every form of the garden's builds on.

      **Modifier:** Abstract

      ### Declared Construct

      The contract of a form that names itself.

      **Modifier:** Interface

      | Field | Specified By | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Construct | Instance | true | | text | the form's definition |
      | Extends | Instance | false | none | text | the form it extends |

      ### Ordered Construct

      The contract of a form whose beds stand in an order.

      **Modifier:** Interface \
      **Extends:** `§ Constructs § Declared Construct`

      | Field | Specified By | Required | Default Value | Values | Holds |
      |---|---|---|---|---|---|
      | Order | Instance | false | any | text | the order of its beds |
      | Extends | Instance | false | none | text | the form it extends |
      ```

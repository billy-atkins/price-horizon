## Test Fixtures

**Records:**
  - **Fixture:** ledger-python \
    **Holds:** a Python module defining a constant, the classes Base, Ledger and Receipt and the function append_entry, with Ledger extending Base, a method that constructs a Receipt and calls append_entry, a different constructor and call inside a string and another call inside a comment, a canon-spec annotation over the constant and two app-spec annotations of `specs/target.md` over the class Ledger \
    **Snippet:**

      ```python
      # @canon-spec: specs/target.md § Table
      LIMIT = 3


      class Base:
          pass


      # @app-spec: specs/target.md § Target
      # @app-spec: specs/target.md § Target § Child
      class Ledger(Base):
          def post(self, entry):
              text = "Fake() and calls_in_a_string()"  # calls_in_a_comment()
              receipt = Receipt(entry)
              return append_entry(receipt)


      class Receipt:
          def __init__(self, entry):
              self.entry = entry


      def append_entry(receipt):
          return receipt
      ```

  - **Fixture:** ledger-typescript \
    **Holds:** a TypeScript file defining the interface Auditable, the classes Base and Ledger and the function appendEntry, with Ledger extending Base and implementing Auditable, a method that constructs a Receipt and calls appendEntry, a different constructor and call inside a string and another call inside a comment, and an app-spec annotation of `specs/target.md` over the class Ledger \
    **Snippet:**

      ```typescript
      interface Auditable {
        audit(): void;
      }

      class Base {}

      // @app-spec: specs/target.md § Target
      export class Ledger extends Base implements Auditable {
        post(entry: Entry): Receipt {
          const text = "new Fake() and callsInAString()"; // callsInAComment()
          const receipt = new Receipt(entry);
          return appendEntry(receipt);
        }

        audit(): void {}
      }

      function appendEntry(receipt: Receipt): Receipt {
        return receipt;
      }
      ```

  - **Fixture:** ledger-typescript-returning-a-copy \
    **Holds:** a TypeScript file with a class Ledger extending Base and implementing Auditable, a method that constructs a Receipt and calls appendEntry, a different constructor and call inside a string and another call inside a comment, an app-spec annotation of `specs/target.md` over the class, and a function appendEntry returning a copy of the receipt it is given, where that of ledger-typescript returns the receipt \
    **Snippet:**

      ```typescript
      interface Auditable {
        audit(): void;
      }

      class Base {}

      // @app-spec: specs/target.md § Target
      export class Ledger extends Base implements Auditable {
        post(entry: Entry): Receipt {
          const text = "new Fake() and callsInAString()"; // callsInAComment()
          const receipt = new Receipt(entry);
          return appendEntry(receipt);
        }

        audit(): void {}
      }

      function appendEntry(receipt: Receipt): Receipt {
        return receipt.copy();
      }
      ```

  - **Fixture:** ledger-csharp \
    **Holds:** a C# file defining the classes Base and Ledger, with Ledger extending Base and implementing IAuditable, a method that constructs a Receipt and calls AppendEntry, a method of Ledger's own, a different constructor and call inside a string and another call inside a comment, and an app-spec annotation of `specs/target.md` over the class Ledger \
    **Snippet:**

      ```csharp
      namespace Sample;

      public class Base { }

      // @app-spec: specs/target.md § Target § Child
      public class Ledger : Base, IAuditable
      {
          public Receipt Post(Entry entry)
          {
              var text = "new Fake() and CallsInAString()"; // CallsInAComment()
              var receipt = new Receipt(entry);
              return AppendEntry(receipt);
          }

          private Receipt AppendEntry(Receipt receipt)
          {
              return receipt;
          }
      }
      ```

  - **Fixture:** ledger-table-sql \
    **Holds:** an SQL file creating one table under an app-spec annotation of `specs/target.md § Table` \
    **Snippet:**

      ```sql
      -- @app-spec: specs/target.md § Table
      create table ledger_entry (id integer primary key);
      ```

  - **Fixture:** ledger-settings-yaml \
    **Holds:** a YAML file of one setting under an app-spec annotation of `specs/target.md § Target` \
    **Snippet:**

      ```yaml
      # @app-spec: specs/target.md § Target
      ledger:
        retries: 3
      ```

  - **Fixture:** bird-citing-product-target \
    **Holds:** an application function citing the Target section of the bird product spec \
    **Snippet:**

      ```python
      # @app-spec: specs/application/product/bird.md § Target
      def bird():
          return "heron"
      ```

  - **Fixture:** bird-citing-a-child-of-the-target \
    **Holds:** an application function citing the section Nest, under Target, of the bird product spec \
    **Snippet:**

      ```python
      # @app-spec: specs/application/product/bird.md § Target § Nest
      def nest():
          return "reeds"
      ```

  - **Fixture:** ledger-tsx \
    **Holds:** a component assigned to a constant and holding a call, a call resembling it inside a string, a class Store extending Base and implementing Auditable whose method save constructs a Receipt, and a comment holding a class Fake of the same shape \
    **Snippet:**

      ```tsx
      export const Ledger = () => <div>{post()}</div>;
      const text = "post()";
      class Store extends Base implements Auditable { save() { return new Receipt(); } }
      // class Fake extends Fake implements Fake { save() { new Fake(); } }
      ```

  - **Fixture:** ledger-js \
    **Holds:** a class Ledger extending Base whose method post calls appendEntry and constructs a Receipt, a string holding a class Fake of the same shape, and a comment holding a call of appendEntry \
    **Snippet:**

      ```javascript
      class Ledger extends Base { post() { appendEntry(); return new Receipt(); } }
      const text = "class Fake extends Fake { post() { new Fake(); } }";
      // appendEntry();
      ```

  - **Fixture:** interpolated-call \
    **Holds:** a real call in a template substitution and a lookalike in the adjacent literal \
    **Snippet:**

      ```javascript
      function hello() { return `Fake() ${test()}`; }
      ```

  - **Fixture:** partial-declaration \
    **Holds:** a complete class followed by a damaged function declaration \
    **Snippet:**

      ```typescript
      class Ledger {}
      function unfinished(
      ```

  - **Fixture:** hcl-test-file \
    **Holds:** a Terraform test file, its two blocks a set of variables and a run, neither a definition the search names \
    **Snippet:**

      ```hcl
      variables {
        fare = 3
      }

      run "fare" {
        command = plan
      }
      ```

  - **Fixture:** hcl-test-file-damaged \
    **Holds:** a Terraform test file whose one block is never closed and holds a doubled equals sign \
    **Snippet:**

      ```hcl
      run "fare" {
        command = = plan
      ```

  - **Fixture:** hcl-comment-alone \
    **Holds:** a Terraform file holding one comment and no block \
    **Snippet:**

      ```hcl
      # the fares are set by the harbor
      ```

  - **Fixture:** ambiguous-header \
    **Holds:** a function declaration in a header with no indication of the owning language \
    **Snippet:**

      ```text
      void settle(void);
      ```

  - **Fixture:** heron-feature \
    **Holds:** an acceptance scenario naming a step with the same spelling as a function \
    **Snippet:**

      ```gherkin
      Feature: Bird sightings
        Scenario: Estuary
          Given heron()
      ```

  - **Fixture:** ledger-go \
    **Holds:** a type Ledger whose method post, written Post, calls appendEntry and constructs a Receipt, and a comment holding a function Fake with two calls \
    **Snippet:**

      ```go
      package ledger
      type Ledger struct{}
      func (l Ledger) Post() { appendEntry(); _ = Receipt{} }
      // func Fake() { appendEntry(); Fake() }
      ```

  - **Fixture:** ledger-python-generic \
    **Holds:** a generic function named post, in a form Python 3.12 reads and Python 3.11 does not, calling append_entry, and a comment holding a function Fake with the same call \
    **Snippet:**

      ```python
      def post[T](item: T) -> T:
          return append_entry(item)
      # def Fake(): append_entry(item)
      ```

  - **Fixture:** catalog-calls \
    **Holds:** grammar, owner, declaration span, call line and source with a comment lookalike. Optional fields override the declaration name, call name and declaration line \
    **Snippet:**

      ```json
      [
        ["java","Ledger.post",1,1,1,"class Ledger { void post() { appendEntry(); } }\n// Fake()"],
        ["c","post",1,1,1,"void post(void) { appendEntry(); }\n// Fake()"],
        ["cpp","post",1,1,1,"void post() { appendEntry(); }\n// Fake()"],
        ["rust","post",1,1,1,"fn post() { appendEntry(); }\n// Fake()"],
        ["kotlin","post",1,1,1,"fun post() { appendEntry() }\n// Fake()"],
        ["ruby","post",1,3,2,"def post\n  appendEntry()\nend\n# Fake()"],
        ["swift","post",1,1,1,"func post() { appendEntry() }\n// Fake()"],
        ["php","post",1,1,1,"<?php function post() { appendEntry(); }\n// Fake()"],
        ["scala","Ledger.post",1,1,1,"object Ledger { def post(): Unit = appendEntry() }\n// Fake()"],
        ["lua","post",1,1,1,"function post() appendEntry() end\n-- Fake()"],
        ["bash","post",1,1,1,"post() { appendEntry; }\n# Fake()"],
        ["zig","post",1,1,1,"fn post() void { appendEntry(); }\n// Fake()"],
        ["perl","post",1,1,1,"sub post { appendEntry(); }\n# Fake()"],
        ["nim","post",1,1,1,"proc post() = appendEntry()\n# Fake()"],
        ["solidity","Ledger.post",1,1,1,"contract Ledger { function post() public { appendEntry(); } }\n// Fake()"],
        ["powershell","post",1,1,1,"function post { appendEntry }\n# Fake()"],
        ["haskell","post",1,1,1,"post x = appendEntry x\n-- Fake()"],
        ["erlang","post",2,2,2,"-module(ledger).\npost() -> appendEntry().\n% Fake()"],
        ["sql","post",1,1,1,"CREATE VIEW post AS SELECT appendEntry();\n-- Fake()"],
        ["arduino","post",1,1,1,"void post() { appendEntry(); }\n// Fake()\n"],
        ["cuda","post",1,1,1,"void post() { appendEntry(); }\n// Fake()\n"],
        ["d","post",1,1,1,"void post() { appendEntry(); }\n// Fake()\n"],
        ["glsl","post",1,1,1,"void post() { appendEntry(); }\n// Fake()\n"],
        ["hlsl","post",1,1,1,"void post() { appendEntry(); }\n// Fake()\n"],
        ["ispc","post",1,1,1,"void post() { appendEntry(); }\n// Fake()\n"],
        ["objc","post",1,1,1,"void post() { appendEntry(); }\n// Fake()\n"],
        ["opencl","post",1,1,1,"void post() { appendEntry(); }\n// Fake()\n"],
        ["gdshader","post",1,1,1,"void post() { appendEntry(); }\n// Fake()\n"],
        ["slang","post",1,1,1,"void post() { appendEntry(); }\n// Fake()\n"],
        ["vala","post",1,1,1,"void post() { appendEntry(); }\n// Fake()\n"],
        ["nqc","post",1,1,1,"void post() { appendEntry(); }\n// Fake()\n"],
        ["enforce","post",1,1,1,"void post() { appendEntry(); }\n// Fake()\n"],
        ["sourcepawn","post",1,1,1,"void post() { appendEntry(); }\n// Fake()\n"],
        ["c3","post",1,1,1,"fn void post() { appendEntry(); }\n// Fake()\n"],
        ["apex","Ledger.post",1,1,1,"class Ledger { void post() { appendEntry(); } }\n// Fake()\n"],
        ["awk","post",1,1,1,"function post() { appendEntry() }\n# Fake()\n"],
        ["ballerina","post",1,1,1,"function post() { appendEntry(); }\n// Fake()\n"],
        ["cairo","post",1,1,1,"fn post() { appendEntry(); }\n// Fake()\n"],
        ["sway","post",1,1,1,"fn post() { appendEntry(); }\n// Fake()\n"],
        ["wesl","post",1,1,1,"fn post() { appendEntry(); }\n// Fake()\n"],
        ["crystal","post",1,3,2,"def post\n  appendEntry()\nend\n# Fake()\n"],
        ["cython","post",1,2,2,"def post():\n    appendEntry()\n# Fake()\n"],
        ["mojo","post",1,2,2,"def post():\n    appendEntry()\n# Fake()\n"],
        ["snakemake","post",1,2,2,"def post():\n    appendEntry()\n# Fake()\n"],
        ["starlark","post",1,2,2,"def post():\n    appendEntry()\n# Fake()\n"],
        ["elm","post",1,1,1,"post x = appendEntry x\n-- Fake()\n"],
        ["gren","post",1,1,1,"post x = appendEntry x\n-- Fake()\n"],
        ["gdscript","post",1,2,2,"func post():\n    appendEntry()\n# Fake()\n"],
        ["groovy","post",1,1,1,"def post() { appendEntry() }\n// Fake()\n"],
        ["hack","post",2,2,2,"<?hh\nfunction post(): void { appendEntry(); }\n// Fake()\n"],
        ["haxe","Ledger.post",1,1,1,"class Ledger { function post() { appendEntry(); } }\n// Fake()\n"],
        ["julia","post",1,3,2,"function post()\n appendEntry()\nend\n# Fake()\n"],
        ["luau","post",1,1,1,"function post() appendEntry() end\n-- Fake()\n"],
        ["teal","post",1,1,1,"function post() appendEntry() end\n-- Fake()\n"],
        ["matlab","post",1,3,2,"function post()\n appendEntry();\nend\n% Fake()\n"],
        ["moonbit","post",1,1,1,"fn post() -> Unit { appendEntry() }\n// Fake()\n"],
        ["motoko","post",1,1,1,"func post() { appendEntry(); }\n// Fake()\n"],
        ["odin","post",1,1,1,"post :: proc() { appendEntry() }\n// Fake()\n"],
        ["openscad","post",1,1,1,"module post() { appendEntry(); }\n// Fake()\n"],
        ["pascal","Ledger.post",2,3,3,"program Ledger;\nprocedure post;\nbegin appendEntry(); end;\nbegin end.\n// Fake()\n"],
        ["postgres","post",1,1,1,"CREATE VIEW post AS SELECT appendEntry();\n-- Fake()\n"],
        ["sql_bigquery","post",1,1,1,"CREATE VIEW post AS SELECT appendEntry();\n-- Fake()\n"],
        ["squirrel","post",1,1,1,"function post() { appendEntry(); }\n// Fake()\n"],
        ["systemverilog","post",1,1,1,"function void post(); appendEntry(); endfunction\n// Fake()\n"],
        ["tcl","post",1,1,1,"proc post {} { appendEntry }\n# Fake()\n"],
        ["v","post",1,1,1,"fn post() { appendEntry() }\n// Fake()\n"],
        ["elisp","post",1,1,1,"(defun post () (appendEntry))\n; Fake()\n"],
        ["ocaml","post",1,1,1,"let post x = appendEntry x (* Fake() *)\n"],
        ["elixir","Ledger.post",2,2,2,"defmodule Ledger do\n  def post(), do: appendEntry()\nend\n# Fake()\n"],
        ["actionscript","post",1,1,1,"function post():void { appendEntry(); }\n// Fake()\n"],
        ["al","Ledger.post",2,5,4,"codeunit 50100 Ledger {\nprocedure post()\nbegin\nappendEntry();\nend;\n}\n// Fake()\n"],
        ["applescript","post",1,3,2,"on post()\n appendEntry()\nend post\n-- Fake()\n"],
        ["brightscript","post",1,3,2,"sub post()\n appendEntry()\nend sub\n' Fake()\n"],
        ["chuck","post",1,1,1,"fun void post() { appendEntry(); }\n// Fake()\n"],
        ["cmake","post",1,3,2,"function(post)\n appendEntry()\nendfunction()\n# Fake()\n"],
        ["faust","post",1,1,1,"post(x) = appendEntry(x);\n// Fake()\n"],
        ["gap","post",1,1,1,"post := function() appendEntry(); end;\n# Fake()\n"],
        ["hare","post",1,1,1,"fn post() void = { appendEntry(); };\n// Fake()\n"],
        ["jai","post",1,1,1,"post :: () { appendEntry(); }\n// Fake()\n"],
        ["jsonnet","post",1,1,1,"local post() = appendEntry(); post\n// Fake()\n"],
        ["less","post",1,1,1,".post() { .appendEntry(); }\n// Fake()\n"],
        ["pkl","post",1,1,1,"function post() = appendEntry()\n// Fake()\n"],
        ["pony","Ledger.post",2,2,2,"class Ledger\n  fun post() => appendEntry()\n// Fake()\n"],
        ["qmljs","post",1,1,1,"Item { function post() { appendEntry(); } }\n// Fake()\n"],
        ["slint","Ledger.post",1,1,1,"component Ledger { function post() { appendEntry(); } }\n// Fake()\n"],
        ["systemtap","post",1,1,1,"function post() { appendEntry() }\n// Fake()\n"],
        ["tact","post",1,1,1,"fun post() { appendEntry(); }\n// Fake()\n"],
        ["templ","post",2,2,2,"package ledger\nfunc post() { appendEntry() }\n// Fake()\n"],
        ["wolfram","post",1,1,1,"post[x_] := appendEntry[x] (* Fake[] *)\n"],
        ["wgsl","post",1,1,1,"fn post() { let x = appendEntry(); }\n// Fake()\n"],
        ["wgsl_bevy","post",1,1,1,"fn post() { let x = appendEntry(); }\n// Fake()\n"],
        ["ada","post",1,4,3,"procedure post is\nbegin\n appendEntry;\nend post;\n-- Fake()\n"],
        ["aiken","post",1,1,1,"fn post() { append_entry() }\n// Fake()\n","post","append_entry",1],
        ["amber","post",1,3,2,"fun post() {\n appendEntry()\n}\n// Fake()\n"],
        ["asm","post",1,2,2,"post:\n call appendEntry\n# Fake()\n"],
        ["bpftrace","post",1,1,1,"kprobe:post { appendEntry(); }\n// Fake()\n"],
        ["bsl","post",1,3,2,"Процедура post()\n appendEntry();\nКонецПроцедуры\n// Fake()\n"],
        ["circom","post",2,2,2,"pragma circom 2.0.0;\nfunction post() { return appendEntry(); }\n// Fake()\n"],
        ["clarity","post",1,1,1,"(define-private (post) (appendEntry))\n;; Fake()\n"],
        ["clojure","post",1,1,1,"(defn post [] (appendEntry))\n; Fake()\n"],
        ["cobol","post",1,5,4,"       IDENTIFICATION DIVISION.\n       PROGRAM-ID. post.\n       PROCEDURE DIVISION.\n           CALL \"appendEntry\".\n           STOP RUN.\n       *> Fake()\n","post","appendEntry",2],
        ["commonlisp","post",1,1,1,"(defun post () (appendEntry))\n; Fake()\n"],
        ["dart","post",1,1,1,"void post() { appendEntry(); }\n// Fake()\n"],
        ["elvish","post",1,1,1,"fn post { appendEntry }\n# Fake()\n"],
        ["fennel","post",1,1,1,"(fn post [] (appendEntry))\n; Fake()\n"],
        ["fish","post",1,3,2,"function post\n appendEntry\nend\n# Fake()\n"],
        ["forth","post",1,1,1,": post appendEntry ;\n\\ Fake()\n"],
        ["fortran","post",1,4,2,"subroutine post()\ncall appendEntry()\nend subroutine post\n! Fake()\n"],
        ["fsharp","post",1,3,1,"let post x = appendEntry x\n// Fake()\n"],
        ["func","post",1,1,1,"int post() { return appendEntry(); }\n;; Fake()\n"],
        ["gleam","post",1,1,1,"pub fn post() { append_entry() }\n// Fake()\n","post","append_entry",1],
        ["gn","post",1,1,1,"template(\"post\") { appendEntry() }\n# Fake()\n"],
        ["gnuplot","post",1,1,1,"post(x) = appendEntry(x)\n# Fake()\n"],
        ["idris","post",1,1,1,"post x = appendEntry x\n-- Fake()\n"],
        ["janet","post",1,1,1,"(defn post [] (appendEntry))\n# Fake()\n"],
        ["jq","post",1,1,1,"def post: appendEntry; .\n# Fake()\n"],
        ["koto","post",1,2,1,"post = |x| appendEntry x\n# Fake()\n"],
        ["lean","post",1,1,1,"def post (x : Nat) := appendEntry x\n-- Fake()\n"],
        ["llvm","@post",1,4,2,"define void @post() {\n call void @appendEntry()\n ret void\n}\n; Fake()\n","@post","@appendEntry",1],
        ["m68k","post",1,2,2,"post:\n jsr appendEntry\n; Fake()\n"],
        ["make","post",1,3,2,"post:\n\t$(call appendEntry)\n# Fake()\n"],
        ["move","ledger.post",1,1,1,"module 0x1::ledger { fun post() { appendEntry(); } }\n// Fake()\n"],
        ["nasm","post",1,2,2,"post:\n call appendEntry\n; Fake()\n"],
        ["nix","post",1,1,1,"let post = x: appendEntry x; in post\n# Fake()\n"],
        ["nushell","post",1,1,1,"def post [] { appendEntry }\n# Fake()\n"],
        ["picat","post",1,2,1,"post => appendEntry.\n% Fake()\n"],
        ["postscript","post",1,1,1,"/post { appendEntry } def\n% Fake()\n"],
        ["prolog","post",1,2,1,"post :- appendEntry.\n% Fake()\n"],
        ["purescript","Ledger.post",2,2,2,"module Ledger where\npost x = appendEntry x\n-- Fake()\n"],
        ["r","post",1,1,1,"post <- function() { appendEntry() }\n# Fake()\n"],
        ["racket","post",2,2,2,"#lang racket\n(define (post) (appendEntry))\n; Fake()\n"],
        ["reason","post",1,1,1,"let post = () => appendEntry();\n// Fake()\n"],
        ["rescript","post",1,1,1,"let post = () => appendEntry()\n// Fake()\n"],
        ["robot","post",2,5,3,"*** Keywords ***\npost\n    appendEntry\n# Fake()\n"],
        ["roc","post",1,1,1,"post = |x| appendEntry(x)\n# Fake()\n"],
        ["scheme","post",1,1,1,"(define (post) (appendEntry))\n; Fake()\n"],
        ["smalltalk","post",1,4,2,"post\n self appendEntry.\n\" Fake()\"\n"],
        ["sml","post",1,1,1,"fun post x = appendEntry x\n(*  Fake() *)\n"],
        ["stan","post",1,1,1,"functions { void post() { appendEntry(); } }\n// Fake()\n"],
        ["vb","Ledger.post",2,5,3,"Module Ledger\nSub post()\nappendEntry()\nEnd Sub\nEnd Module\n' Fake()\n"],
        ["vhdl","post",2,5,4,"package body ledger is\nprocedure post is\nbegin\nappendEntry;\nend procedure;\nend package body;\n-- Fake()\n"],
        ["vim","Post",1,3,2,"function! Post()\n call AppendEntry()\nendfunction\n\" Fake()\n","Post","AppendEntry",1],
        ["wat","$post",1,1,1,"(module (func $post call $appendEntry))\n;; Fake()\n","$post","$appendEntry",1],
        ["wast","$post",1,1,1,"(module (func $post call $appendEntry))\n;; Fake()\n","$post","$appendEntry",1],
        ["x86asm","post",1,2,2,"post:\n call appendEntry\n# Fake()\n"],
        ["xquery","post",1,1,1,"declare function local:post() { local:appendEntry() }; 1\n(: Fake() :)\n"],
        ["yul","post",1,1,1,"object \"Ledger\" { code { function post() { appendEntry() } } }\n// Fake()\n"],
        ["zsh","post",1,1,1,"post() { appendEntry; }\n# Fake()\n"],
        ["scss","post",1,1,1,"@mixin post { @include appendEntry; }\n// Fake()\n"],
        ["tera","post",1,1,1,"{% macro post() %}{{ appendEntry() }}{% endmacro %}\n{# Fake() #}\n"],
        ["bicep","post",1,1,1,"var post = appendEntry()\n// Fake()\n"],
        ["cfml","post",1,1,1,"<cffunction name=\"post\"><cfset appendEntry()></cffunction>\n<!--- Fake() --->\n"],
        ["cue","post",1,1,1,"post: appendEntry()\n// Fake()\n"],
        ["kcl","post",1,1,1,"post = appendEntry()\n# Fake()\n"],
        ["kusto","post",1,1,1,"let post = appendEntry(); post\n// Fake()\n"],
        ["latex","\\post",1,1,1,"\\newcommand{\\post}{\\appendEntry}\n% Fake()\n","\\post","\\appendEntry",1],
        ["meson","post",1,1,1,"post = appendEntry()\n# Fake()\n"],
        ["mlir","@post",1,1,1,"module { func.func @post() { func.call @appendEntry() : () -> () return } }\n// Fake()\n","@post","@appendEntry",1],
        ["puppet","post",1,1,1,"function post() { appendEntry() }\n# Fake()\n"],
        ["ql","post",1,1,1,"predicate post() { appendEntry() }\n// Fake()\n"],
        ["sas","post",1,3,2,"%macro post;\n %appendEntry();\n%mend;\n/* Fake() */\n"],
        ["typst","post",1,1,1,"#let post() = appendEntry()\n// Fake()\n"],
        ["wdl","post",2,2,2,"version 1.0\nworkflow post { call appendEntry }\n# Fake()\n"],
        ["yuck","post",1,1,1,"(defwidget post [] (appendEntry))\n; Fake()\n"],
        ["abl","post",1,3,2,"PROCEDURE post:\n RUN appendEntry.\nEND PROCEDURE.\n/* Fake() */\n"],
        ["agda","post",1,1,1,"post x = appendEntry x\n-- Fake()\n"],
        ["chatito","post",1,4,2,"%[post]\n    ~[appendEntry]\n# Fake()\n"],
        ["earthfile","post",2,4,3,"VERSION 0.8\npost:\n    BUILD +appendEntry\n# Fake()\n"],
        ["gotmpl","post",1,1,1,"{{define \"post\"}}{{template \"appendEntry\" .}}{{end}}\n{{/* Fake() */}}\n"],
        ["koka","post",1,1,1,"fun post(x: int) { appendEntry(x) }\n// Fake()\n"],
        ["leo","ledger.post",2,2,2,"program ledger.aleo {\nfunction post(x: u32) -> u32 { return appendEntry(x); }\n}\n// Fake()\n"],
        ["magik","post",1,3,2,"_method ledger.post()\n _self.appendEntry()\n_endmethod\n# Fake()\n"],
        ["netlinx","post",2,2,2,"PROGRAM_NAME='ledger'\nDEFINE_FUNCTION post() { appendEntry() }\n// Fake()\n"],
        ["nickel","post",1,1,1,"let post = fun x => appendEntry x in post\n# Fake()\n"],
        ["promela","post",1,1,1,"proctype post() { run appendEntry(); }\n/* Fake() */\n"],
        ["rego","ledger.post",2,2,2,"package ledger\npost(x) if { appendEntry(x) }\n# Fake()\n"],
        ["t32","post",1,4,2,"post:\n GOSUB appendEntry\n RETURN\n; Fake()\n"],
        ["unison","post",1,1,1,"post x = appendEntry x\n-- Fake()\n"],
        ["uxntal","post",1,1,1,"@post appendEntry JMP2r\n( Fake() )\n"],
        ["vrl","post",1,1,1,"post = appendEntry()\n# Fake()\n"],
        ["gcode","100",1,4,2,"O100\nM98 P200\nM99\n; Fake()\n","100","200",1],
        ["basic","10",1,1,1,"10 GOSUB 100\n100 RETURN\nREM Fake()\n","10","100",1],
        ["bass","post",1,1,1,"(defn post [] (appendEntry))\n; Fake()\n"],
        ["freebasic","post",2,4,3,"' Fake()\nSub post()\n appendEntry()\nEnd Sub\n"],
        ["hoon","post",2,2,2,"|%\n++  post  (append-entry 1)\n--\n:: Fake()\n","post","append-entry",2],
        ["metamath","post",1,1,1,"post $p x $= appendEntry $.\n$( Fake() $)\n"],
        ["pest","post",1,1,1,"post = { appendentry }\n// Fake()\n","post","appendentry",1],
        ["slisp","post",1,1,1,"(def post () (appendEntry))\n; Fake()\n"],
        ["tql","post",1,1,1,"post = appendEntry()\n// Fake()\n"],
        ["razor","post",2,2,2,"@functions {\n /* Fake() */ void post() { appendEntry(); }\n}\n"],
        ["twig","post",1,1,1,"{% set post = appendEntry() %}\n{# Fake() #}\n"]
      ]
      ```

  - **Fixture:** catalog-relations \
    **Holds:** grammar and source followed by expected lines for constructing Receipt in Ledger.post, extending Base and implementing Auditable in Ledger. A null leaves that operation unverified. Each source closes with a comment holding a class Fake that extends, implements and constructs Fake \
    **Snippet:**

      ```json
      [
        ["java","class Ledger extends Base implements Auditable {\n void post() { new Receipt(); }\n}\n// class Fake extends Fake implements Fake { new Fake(); }\n",2,1,1],
        ["apex","public class Ledger extends Base implements Auditable {\n public void post() { new Receipt(); }\n}\n// class Fake extends Fake implements Fake { new Fake(); }\n",2,1,1],
        ["php","<?php class Ledger extends Base implements Auditable {\n function post() { new Receipt(); }\n}\n// class Fake extends Fake implements Fake { new Fake(); }\n",2,1,1],
        ["hack","<?hh\nclass Ledger extends Base implements Auditable {\n function post(): void { new Receipt(); }\n}\n// class Fake extends Fake implements Fake { new Fake(); }\n",3,2,2],
        ["haxe","class Ledger extends Base implements Auditable {\n function post() { new Receipt(); }\n}\n// class Fake extends Fake implements Fake { new Fake(); }\n",2,1,1],
        ["dart","class Ledger extends Base implements Auditable {\n void post() { new Receipt(); }\n}\n// class Fake extends Fake implements Fake { new Fake(); }\n",2,1,1],
        ["kotlin","class Ledger : Base(), Auditable {\n fun post() { Receipt() }\n}\n// class Fake extends Fake implements Fake { new Fake(); }\n",null,1,null],
        ["scala","class Ledger extends Base with Auditable {\n def post() = new Receipt()\n}\n// class Fake extends Fake implements Fake { new Fake(); }\n",2,1,null],
        ["cpp","class Ledger : public Base {\n void post() { new Receipt(); }\n};\n// class Fake extends Fake implements Fake { new Fake(); }\n",2,1,null],
        ["d","class Ledger : Base, Auditable {\n void post() { new Receipt(); }\n}\n// class Fake extends Fake implements Fake { new Fake(); }\n",2,null,null],
        ["ruby","class Ledger < Base\n def post\n  Receipt.new\n end\nend\n# class Fake extends Fake implements Fake { new Fake(); }\n",3,1,null],
        ["vala","class Ledger : Base, Auditable {\n void post() { new Receipt(); }\n}\n// class Fake extends Fake implements Fake { new Fake(); }\n",2,null,null],
        ["actionscript","class Ledger extends Base implements Auditable {\n function post():void { new Receipt(); }\n}\n// class Fake extends Fake implements Fake { new Fake(); }\n",2,1,1],
        ["rust","struct Ledger;\nimpl Auditable for Ledger {\n fn post() { let r = Receipt {}; }\n}\n// class Fake extends Fake implements Fake { new Fake(); }\n",3,null,2],
        ["crystal","class Ledger < Base\n def post\n  Receipt.new\n end\nend\n# class Fake extends Fake implements Fake { new Fake(); }\n",3,1,null],
        ["solidity","contract Ledger is Base {\n function post() public { new Receipt(); }\n}\n// class Fake extends Fake implements Fake { new Fake(); }\n",2,1,null],
        ["gdscript","class Ledger extends Base:\n func post():\n  Receipt.new()\n# class Fake extends Fake implements Fake { new Fake(); }\n",3,1,null]
      ]
      ```

  - **Fixture:** catalog-gaps \
    **Holds:** a PTX function whose header survives a parse error and a Jinja macro whose call lacks a verified owner \
    **Snippet:**

      ```json
      [
        ["ptx",".func post() {\n call appendEntry;\n ret;\n}"],
        ["jinja2","{% macro post() %}{{ appendEntry() }}{% endmacro %}"]
      ]
      ```

  - **Fixture:** catalog-references \
    **Holds:** grammar, declaration name, owner and span, reference name, owner and line, and source with a misleading name. The reference can belong to a field inside the declaration \
    **Snippet:**

      ```json
      [
        ["css","post","post",1,1,"--appendEntry","post",1,".post { color: var(--appendEntry); }\n/* Fake() */\n"],
        ["graphql","post","post",1,1,"appendEntry","post",1,"query post { appendEntry }\n# Fake()\n"],
        ["proto","post","post",2,2,"appendEntry","post.item",2,"syntax = \"proto3\";\nmessage post { appendEntry item = 1; }\n// Fake()\n"],
        ["hcl","post","post",1,3,"appendEntry","post",2,"resource \"ledger\" \"post\" {\n value = local.appendEntry\n}\n# Fake()\n"],
        ["terraform","post","post",1,3,"appendEntry","post",2,"resource \"ledger\" \"post\" {\n value = local.appendEntry\n}\n# Fake()\n"],
        ["html","post","post",1,1,"appendEntry","post",1,"<div id=\"post\" class=\"appendEntry\"></div>\n<!-- Fake() -->\n"],
        ["pug","post","post",1,3,"appendEntry","post",2,"mixin post()\n  appendEntry\n// Fake()\n"],
        ["abnf","post","post",1,2,"appendEntry","post",1,"post = appendEntry\r\n; Fake()\r\n"],
        ["avro","post","Ledger.post",1,1,"appendEntry","Ledger.post",1,"protocol Ledger { record post { appendEntry item; } }\n// Fake()\n"],
        ["capnp","Post","Post",2,2,"AppendEntry","Post",2,"@0xbf5147cbbecf40c1;\nstruct Post { item @0 :AppendEntry; }\n# Fake()\n"],
        ["cedarschema","post","post",1,1,"appendEntry","post.item",1,"entity post { item: appendEntry };\n// Fake()\n"],
        ["concerto","Post","Post",2,4,"AppendEntry","Post.item",3,"namespace org.ledger\nconcept Post {\n o AppendEntry item\n}\n// Fake()\n"],
        ["dbml","post","post",1,3,"appendEntry","post.item",2,"Table post {\n item appendEntry\n}\n// Fake()\n"],
        ["dhall","post","post",1,1,"appendEntry","post",1,"let post = appendEntry in post\n-- Fake()\n"],
        ["dockerfile","post","post",1,1,"appendEntry","post",1,"FROM appendEntry AS post\n# Fake()\n"],
        ["dot","post","post",1,3,"appendEntry","post",1,"digraph post { appendEntry -> item }\n// Fake()\n"],
        ["ebnf","post","post",1,1,"appendEntry","post",1,"post = appendEntry ;\n(* Fake() *)\n"],
        ["eiffel","post","LEDGER.post",3,3,"appendEntry","LEDGER.post",3,"class LEDGER\nfeature\n post do appendEntry end\nend\n-- Fake()\n"],
        ["fidl","Post","Post",2,2,"AppendEntry","Post",2,"library ledger;\ntype Post = struct { item AppendEntry; };\n// Fake()\n"],
        ["flatbuffers","Post","Post",1,1,"AppendEntry","Post",1,"table Post { item:AppendEntry; }\n// Fake()\n"],
        ["fsharp_signature","post","Ledger.post",2,2,"appendEntry","Ledger.post",2,"module Ledger\nval post : appendEntry -> int\n// Fake()\n"],
        ["gpr","post","post",1,1,"appendEntry","post",1,"project post extends \"appendEntry\" is end post;\n-- Fake()\n"],
        ["idl","post","post",1,1,"appendEntry","post",1,"struct post { appendEntry item; };\n// Fake()\n"],
        ["just","post","post",1,3,"appendEntry","post",1,"post: appendEntry\n  echo hello\n# Fake()\n"],
        ["linkerscript","post","post",1,1,"appendEntry","post",1,"post = appendEntry;\n/* Fake() */\n"],
        ["nearley","post","post",1,2,"appendEntry","post",1,"post -> appendEntry\n# Fake()\n"],
        ["ninja","post","post",1,2,"appendEntry","post",1,"build post: appendEntry\n# Fake()\n"],
        ["ocaml_interface","post","post",1,1,"appendEntry","post",1,"val post : appendEntry -> int\n(* Fake() *)\n"],
        ["ohm","post","Ledger.post",2,2,"appendEntry","Ledger.post",2,"Ledger {\n post = appendEntry\n}\n// Fake()\n"],
        ["prisma","Post","Post",1,3,"AppendEntry","Post.item",2,"model Post {\n item AppendEntry\n}\n// Fake()\n"],
        ["rbs","Post","Post",1,2,"AppendEntry","Post",1,"class Post < AppendEntry\nend\n# Fake()\n"],
        ["smithy","Post","Post",2,2,"AppendEntry","Post",2,"namespace ledger\nstructure Post { item: AppendEntry }\n// Fake()\n"],
        ["spicedb","post","post",1,3,"appendEntry","post.item",2,"definition post {\n relation item: appendEntry\n}\n// Fake()\n"],
        ["tablegen","Post","Post",1,1,"AppendEntry","Post",1,"def Post : AppendEntry;\n// Fake()\n"],
        ["thrift","Post","Post",1,1,"AppendEntry","Post",1,"struct Post { 1: AppendEntry item }\n// Fake()\n"],
        ["tlaplus","post","post",2,2,"appendEntry","post",2,"---- MODULE Ledger ----\npost == appendEntry\n====\n\\\\* Fake()\n"],
        ["typespec","Post","Post",1,1,"AppendEntry","Post",1,"model Post extends AppendEntry {}\n// Fake()\n"],
        ["ungrammar","Post","Post",1,1,"AppendEntry","Post",1,"Post = AppendEntry\n// Fake()\n"],
        ["varlink","Post","Post",2,2,"AppendEntry","Post",2,"interface org.ledger\ntype Post (item: AppendEntry)\n# Fake()\n"],
        ["wit","post","post",2,2,"append-entry","post.item",2,"package ledger:sample;\ninterface post { type item = append-entry; }\n// Fake()\n"],
        ["yang","post","post",1,1,"appendEntry","post",1,"module post { namespace \"urn:post\"; prefix p; import appendEntry { prefix a; } }\n// Fake()\n"],
        ["yara","post","post",1,1,"appendEntry","post",1,"rule post { condition: appendEntry }\n// Fake()\n"],
        ["baml","Post","Post",1,3,"AppendEntry","Post",2,"class Post {\n item AppendEntry\n}\n// Fake()\n"],
        ["bitbake","post","post",1,1,"appendEntry","post",1,"post = \"${appendEntry}\"\n# Fake()\n"],
        ["cylc","post","post",3,3,"appendEntry","post",3,"[scheduling]\n    [[graph]]\n        R1 = post => appendEntry\n# Fake()\n"],
        ["devicetree","post","post",2,2,"appendEntry","post",2,"/dts-v1/;\n/ { post: item { target = <&appendEntry>; }; };\n// Fake()\n"],
        ["dtd","post","post",1,1,"appendEntry","post",1,"<!ELEMENT post (appendEntry)>\n<!-- Fake() -->\n"],
        ["fga","post","post",3,5,"appendEntry","post.viewer",5,"model\n  schema 1.1\ntype post\n  relations\n    define viewer: [appendEntry]\n# Fake()\n"],
        ["firrtl","post","post",2,3,"appendEntry","post",3,"circuit post :\n  module post :\n    inst x of appendEntry\n; Fake()\n"],
        ["fluent","post","post",1,2,"appendEntry","post",1,"post = { appendEntry }\n# Fake()\n"],
        ["goctl","Post","Post",2,2,"AppendEntry","Post.Item",2,"syntax = \"v1\"\ntype Post { Item AppendEntry }\n// Fake()\n"],
        ["haskell_persistent","Post","Post",1,2,"AppendEntry","Post.item",2,"Post\n    item AppendEntry\n-- Fake()\n"],
        ["hdl","Post","Post",1,1,"AppendEntry","Post",1,"CHIP Post { IN a; OUT b; PARTS: AppendEntry(a=a,b=b); }\n// Fake()\n"],
        ["htmldjango","post","post",1,1,"appendEntry","post",1,"{% block post %}{{ appendEntry }}{% endblock %}\n{# Fake() #}\n"],
        ["kconfig","POST","POST",1,4,"APPENDENTRY","POST",3,"config POST\n bool \"Post\"\n depends on APPENDENTRY\n# Fake()\n"],
        ["lalrpop","Post","Post",2,2,"AppendEntry","Post",2,"grammar;\npub Post: () = AppendEntry;\n// Fake()\n"],
        ["ld","post","post",1,1,"appendEntry","post",1,"SECTIONS { post = appendEntry; }\n/* Fake() */\n"],
        ["liquid","post","post",1,1,"appendEntry","post",1,"{% assign post = appendEntry %}\n{% comment %} Fake() {% endcomment %}\n"],
        ["menhir","post","post",2,2,"appendEntry","post",2,"%%\npost: appendEntry { () }\n/* Fake() */\n"],
        ["penrose","Post","Post",1,1,"AppendEntry","Post",1,"type Post <: AppendEntry\n-- Fake()\n"],
        ["proverif","post","post",1,1,"appendEntry","post",1,"let post = appendEntry.\n(* Fake() *)\n"],
        ["quint","post","Ledger.post",1,1,"appendEntry","Ledger.post",1,"module Ledger { def post(x) = appendEntry(x) }\n// Fake()\n"],
        ["smali","post","post",1,4,"appendEntry","post",2,".class public Lpost;\n.super LappendEntry;\n# Fake()\n"],
        ["snl","post","post",1,2,"appendEntry","post.state.start",2,"program post\nss state { state start { when () { appendEntry(); } state start } }\n// Fake()\n"],
        ["souffle","post","post",2,2,"appendEntry","post",2,".decl post(x:number)\npost(x) :- appendEntry(x).\n// Fake()\n"],
        ["sysml","Post","Ledger.Post",1,1,"AppendEntry","Ledger.Post",1,"package Ledger { part def Post :> AppendEntry; }\n// Fake()\n"],
        ["systemrdl","post","post",1,1,"appendEntry","post",1,"addrmap post { appendEntry item; };\n// Fake()\n"],
        ["typoscript","post","post",1,2,"appendEntry","post",1,"post < appendEntry\n# Fake()\n"],
        ["verilog","post","post",1,1,"appendEntry","post",1,"module post(); appendEntry item(); endmodule\n// Fake()\n"],
        ["batch","post","post",1,2,"appendEntry","post",2,":post\ngoto :appendEntry\nrem Fake()\n"],
        ["corn","post","post",1,1,"$appendEntry","post",1,"{ post = $appendEntry }\n// Fake()\n"],
        ["cypher","post","post",1,1,"appendEntry","post",1,"CREATE (post:appendEntry)\n// Fake()\n"],
        ["dotenv","post","post",1,1,"appendEntry","post",1,"post=${appendEntry}\n# Fake()\n"],
        ["elsa","post","post",1,1,"appendEntry","post",1,"let post = appendEntry x\n-- Fake()\n"],
        ["facility","Post","Ledger.Post",2,2,"AppendEntry","Ledger.Post",2,"// Fake()\nservice Ledger { data Post { item: AppendEntry; } }\n"],
        ["http","post","post",1,2,"appendEntry","post",1,"@post = {{appendEntry}}\n# Fake()\n"],
        ["ocamllex","post","post",1,1,"appendEntry","post",1,"let post = appendEntry\nrule token = parse\n| post { () }\n(* Fake() *)\n"],
        ["prql","post","post",1,1,"appendentry","post",1,"let post = (from appendentry)\n# Fake()\n"],
        ["rasi","post","post",1,1,"appendEntry","post",1,"post { color: @appendEntry; }\n/* Fake() */\n"],
        ["re2c","post","post",2,2,"appendEntry","post",2,"/*!re2c\n post = appendEntry;\n*/\n// Fake()\n"],
        ["rpmspec","post","post",1,2,"appendEntry","post",1,"%define post %{appendEntry}\n# Fake()\n"],
        ["styled","post","post",1,1,"--appendEntry","post",1,".post { color: var(--appendEntry); }\n/* Fake() */\n"],
        ["werk","post","post",1,2,"appendEntry","post",1,"let post = \"<appendEntry>\"\n# Fake()\n"],
        ["xml","post","post",1,1,"appendEntry","post",1,"<!DOCTYPE post [<!ELEMENT post (appendEntry)> ]><post/>\n<!-- Fake() -->\n"],
        ["xresources","post","post",1,1,"appendEntry","post",1,"#define post appendEntry\n! Fake()\n"],
        ["ziggy_schema","Post","Post",3,3,"AppendEntry","Post.item",3,"/// Fake()\n$ = Post\nstruct Post { item: AppendEntry, }\n"],
        ["alloy","post","post",1,1,"appendEntry","post",1,"post = appendEntry\n// Fake()\n"],
        ["angular","post","post",1,1,"appendEntry","post",1,"<div id=\"post\" class=\"appendEntry\"></div>\n<!-- Fake() -->\n"],
        ["astro","post","post",1,1,"appendEntry","post",1,"<div id=\"post\" class=\"appendEntry\"></div>\n<!-- Fake() -->\n"],
        ["blade","post","post",1,1,"appendEntry","post",1,"<div id=\"post\" class=\"appendEntry\"></div>\n<!-- Fake() -->\n"],
        ["cedar","post","post",1,2,"appendEntry","post",2,"@id(\"post\")\npermit(principal, action, resource) when { appendEntry(principal) };\n// Fake()\n"],
        ["foam","post","post",1,1,"appendEntry","post",1,"post $appendEntry;\n// Fake()\n"],
        ["fusion","Ledger.Post","Ledger.Post",1,1,"Ledger.AppendEntry","Ledger.Post",1,"prototype(Ledger.Post) < prototype(Ledger.AppendEntry)\n# Fake()\n"],
        ["haml","#post","#post",1,2,"appendEntry","#post",1,"%div#post.appendEntry\n/ Fake()\n"],
        ["heex","post","post",1,1,"appendEntry","post",1,"<div id=\"post\" class=\"appendEntry\"></div>\n<!-- Fake() -->\n"],
        ["hocon","post","post",1,1,"appendEntry","post",1,"post = ${appendEntry}\n# Fake()\n"],
        ["hurl","post","post",3,3,"appendEntry","post",3,"GET https://example.org\n[Options]\nvariable: post={{appendEntry}}\n# Fake()\n"],
        ["llvm_mir","bb.0.post","bb.0.post",1,4,"%bb.1.appendEntry","bb.0.post",2,"bb.0.post:\n  G_BR %bb.1.appendEntry\n; Fake()\n"],
        ["qmldir","post","post",1,4,"appendEntry","post",2,"module post\ndepends appendEntry 1.0\n# Fake()\n"],
        ["slim","post","post",1,1,"appendEntry","post",1,"div#post.appendEntry\n/ Fake()\n"],
        ["ssh_config","post","post",1,4,"appendEntry","post",2,"Host post\n HostName appendEntry\n# Fake()\n"],
        ["superhtml","post","post",1,1,"appendEntry","post",1,"<div id=\"post\" class=\"appendEntry\"></div>\n<!-- Fake() -->\n"],
        ["svelte","post","post",1,1,"appendEntry","post",1,"<div id=\"post\" class=\"appendEntry\"></div>\n<!-- Fake() -->\n"],
        ["sxhkdrc","post","post",1,3,"appendEntry","post",2,"post\n    appendEntry\n# Fake()\n"],
        ["vue","post","post",1,1,"appendEntry","post",1,"<template><div id=\"post\" class=\"appendEntry\"></div></template>\n<!-- Fake() -->\n"],
        ["caddy","post.test","post.test",1,3,"appendEntry","post.test",2,"post.test {\nreverse_proxy appendEntry\n}\n# Fake()\n"],
        ["glimmer","post","post",1,1,"appendEntry","post",1,"{{#let this.appendEntry as |post|}}{{post}}{{/let}}\n{{! Fake() }}\n"],
        ["hyprlang","$post","$post",1,2,"$appendEntry","$post",1,"$post = $appendEntry\n# Fake()\n"],
        ["nginx","$post","$post",1,2,"$appendEntry","$post",1,"set $post $appendEntry;\n# Fake()\n"],
        ["sparql","?post","?post",1,1,"?appendEntry","?post",1,"SELECT (?appendEntry AS ?post) WHERE { ?s ?p ?appendEntry }\n# Fake()\n"],
        ["tmux","post","post",1,1,"$appendEntry","post",1,"post=$appendEntry\n# Fake()\n"],
        ["udev","post","post",1,1,"appendEntry","post",1,"ENV{post}=\"$env{appendEntry}\"\n# Fake()\n"],
        ["query","post","post",1,4,"post","post",2,"(identifier) @post\n(#eq? @post \"appendEntry\")\n; Fake()\n"],
        ["regex","post","post",1,1,"post","post",1,"(?<post>Fake)\\k<post>"],
        ["ghostty","ctrl+p","ctrl+p",1,1,"reload_config","ctrl+p",1,"keybind = ctrl+p=reload_config\n# Fake()\n"],
        ["kitty","ctrl+p","ctrl+p",1,1,"appendEntry","ctrl+p",1,"map ctrl+p launch appendEntry\n# Fake()\n"],
        ["tsql","post","post",1,1,"appendEntry","post",1,"SELECT appendEntry AS post, 'Fake()' AS label FROM Ledger;"]
      ]
      ```

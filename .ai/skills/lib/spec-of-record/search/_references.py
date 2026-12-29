"""References for search."""

import constructs
from . import _identity as search_identity
import ast
import re


def strip_markup(text):
    return re.sub(r"[`*|\\]+", " ", text)


def sentences(text):
    """The sentences eligible for ranking, including a standalone rule."""
    out = [s.strip() for s in re.split(r"(?<=[.?!:;]) ", text)]
    out = [s for s in out if len(s) >= search_identity.SENTENCE]
    return out


def split_passage(text):
    """-> the passages a text is ranked as, none shorter than SENTENCE: a sentence too short to stand alone joins the one
    after it, however long."""
    if len(text) < search_identity.SENTENCE:
        return []
    if len(text) <= search_identity.PASSAGE:
        return [text]
    out, cur = [], ""
    for sentence in re.split(r"(?<=[.?!]) ", text):
        if len(cur) >= search_identity.SENTENCE and len(cur) + len(sentence) + 1 > search_identity.PASSAGE:
            out.append(cur)
            cur = ""
        cur = (cur + " " + sentence).strip()
        while len(cur) > search_identity.PASSAGE:
            out.append(cur[:search_identity.PASSAGE])
            cur = cur[search_identity.PASSAGE:]
    return out + ([cur] if len(cur) >= search_identity.SENTENCE else [])


def item_field(text):
    """-> (indentation, key, value) of a line that is a list item opening with a field, or None. The field's form is
    the one copy the construct module holds."""
    m = constructs.FIELD.match(text)
    return (m.group("indent"), m.group("key"), m.group("value")) if m and m.group("marker") and m.group("value") is not None else None


def bare_field(text):
    """-> (key, value) of a line that is a field standing in no list item, or None."""
    m = constructs.FIELD.match(text)
    return (m.group("key"), m.group("value") or "") if m and not m.group("marker") else None

# ---------------------------------------------------------------------------------------------------------------------
# Code read by a parser for its language

LANGUAGES = {".py": "python", ".ts": "typescript", ".tsx": "tsx", ".cs": "c_sharp"}

# a language with no units: a file of it is one unit, and no structure is searched in it
NO_UNITS = {".yaml": "YAML", ".yml": "YAML", ".json": "JSON", ".toml": "TOML", ".ini": "INI"}
TREE_SITTER = {
    "typescript": {
        "unit": {"class_declaration": "class", "abstract_class_declaration": "class", "interface_declaration": "interface",
                 "function_declaration": "function", "method_definition": "method", "enum_declaration": "enum",
                 "type_alias_declaration": "type"},
        "call": ("call_expression", "function"), "new": ("new_expression", "constructor"),
        "extends": ("extends_clause", "extends_type_clause"), "implements": ("implements_clause",),
        "names": ("identifier", "type_identifier", "property_identifier"), "skip": ("comment", "string", "template_string"),
    },
    "c_sharp": {
        "unit": {"class_declaration": "class", "interface_declaration": "interface", "struct_declaration": "struct",
                 "record_declaration": "record", "enum_declaration": "enum", "method_declaration": "method",
                 "constructor_declaration": "constructor", "local_function_statement": "function"},
        "call": ("invocation_expression", "function"), "new": ("object_creation_expression", "type"),
        "extends": ("base_list",), "implements": ("base_list",),
        "names": ("identifier",), "skip": ("comment", "string_literal", "verbatim_string_literal", "interpolated_string_expression"),
    },
}
TREE_SITTER["tsx"] = TREE_SITTER["typescript"]
TREE_SITTER["javascript"] = dict(TREE_SITTER["typescript"], extends=("class_heritage",))
TREE_SITTER["go"] = dict(TREE_SITTER["typescript"], new=("composite_literal", "type"), unit={"method_declaration": "method",
    "function_declaration": "function", "type_spec": "type"}, names=("identifier", "field_identifier", "type_identifier"))
TREE_SITTER["python"] = dict(TREE_SITTER["typescript"], unit={"function_definition": "function",
    "class_definition": "class"}, call=("call", "function"))

# A compiled tag query does not establish which structural questions it can answer.
# The catalog controls exercise these three operations together on each named grammar.
TAGGED_CALLS = frozenset((
    "abl actionscript ada agda aiken al amber apex applescript arduino asm awk "
    "ballerina bash basic bass bicep bpftrace brightscript bsl c c3 cairo cfml "
    "chatito chuck circom clarity clojure cmake cobol commonlisp cpp crystal cuda "
    "cue cython d dart earthfile elisp elixir elm elvish enforce erlang faust "
    "fennel fish forth fortran freebasic fsharp func gap gcode gdscript gdshader "
    "gleam glsl gn gnuplot gotmpl gren groovy hack hare haskell haxe hlsl hoon "
    "idris ispc jai janet java jq jsonnet julia kcl koka kotlin koto kusto latex "
    "lean leo less llvm lua luau m68k magik make matlab meson metamath mlir mojo "
    "moonbit motoko move nasm netlinx nickel nim nix nqc nushell objc ocaml odin "
    "opencl openscad pascal perl pest php picat pkl pony postgres postscript "
    "powershell prolog promela puppet purescript ql qmljs r racket razor reason "
    "rego rescript robot roc ruby rust sas scala scheme scss slang slint slisp "
    "smalltalk sml snakemake solidity sourcepawn sql sql_bigquery squirrel stan "
    "starlark sway swift systemtap systemverilog t32 tact tcl teal templ tera tql "
    "twig typst unison uxntal v vala vb vhdl vim vrl wast wat wdl wesl wgsl "
    "wgsl_bevy wolfram x86asm xquery yuck yul zig zsh "
).split())
TAGGED_REFERENCES = frozenset((
    "abnf alloy angular astro avro baml batch bitbake blade caddy capnp cedar "
    "cedarschema concerto corn css cylc cypher dbml devicetree dhall dockerfile dot "
    "dotenv dtd ebnf eiffel elsa facility fga fidl firrtl flatbuffers fluent foam "
    "fsharp_signature fusion ghostty glimmer goctl gpr graphql haml "
    "haskell_persistent hcl hdl heex hocon html htmldjango http hurl hyprlang idl "
    "just kconfig kitty lalrpop ld linkerscript liquid llvm_mir menhir nearley nginx "
    "ninja ocaml_interface ocamllex ohm penrose prisma proto proverif prql pug "
    "qmldir query quint rasi rbs re2c regex rpmspec slim smali smithy snl souffle "
    "sparql spicedb ssh_config styled superhtml svelte sxhkdrc sysml systemrdl "
    "tablegen terraform thrift tlaplus tmux tsql typespec typoscript udev ungrammar "
    "varlink verilog vue werk wit xml xresources yang yara ziggy_schema "
).split())
TAG_LIMIT = "operation coverage unverified for this grammar"
EXTRA_CALLS = {"powershell": ("command", "command_name"), "haskell": ("apply", "function"),
                 "erlang": ("call", "expr"), "starlark": ("call", "function")}

# Only claim a relationship when a syntax node distinguishes it from an ordinary
# call or reference. For example, a Java interface list may contain several types.
JAVA_NEW = "(object_creation_expression type: (type_identifier) @constructs)"
JAVA_BASE = "(superclass (type_identifier) @extends)"
RUBY_NEW = '((call receiver: (constant) @constructs method: (identifier) @method) (#eq? @method "new"))'
RELATION_QUERIES = {
    "java": (JAVA_NEW, JAVA_BASE, "(super_interfaces (type_list (type_identifier) @implements))"),
    "apex": (JAVA_NEW, JAVA_BASE, "(interfaces (type_list (type_identifier) @implements))"),
    "php": ("(object_creation_expression (name) @constructs)", "(base_clause (name) @extends)",
            "(class_interface_clause (name) @implements)"),
    "hack": ("(new_expression (qualified_identifier (identifier) @constructs))",
             "(extends_clause (type_specifier (qualified_identifier (identifier) @extends)))",
             "(implements_clause (type_specifier (qualified_identifier (identifier) @implements)))"),
    "dart": ("(new_expression (type_identifier) @constructs)", JAVA_BASE, "(interfaces (type_identifier) @implements)"),
    "haxe": ("(call_expression constructor: (type_name) @constructs)",
             "(class_declaration super_class_name: (type_name) @extends)",
             "(class_declaration interface_name: (type_name) @implements)"),
    "actionscript": ("(new_expression (identifier) @constructs)", "(class_declaration superclass: (identifier) @extends)",
                     "(class_declaration interfaces: (identifier) @implements)"),
    "cpp": ("(new_expression type: (type_identifier) @constructs)", "(base_class_clause (type_identifier) @extends)"),
    "ruby": (RUBY_NEW, "(superclass (constant) @extends)"),
    "crystal": (RUBY_NEW, "(class_def superclass: (constant) @extends)"),
    "scala": ("(instance_expression (type_identifier) @constructs)", "(extends_clause type: (type_identifier) @extends)"),
    "solidity": ("(new_expression name: (type_name (user_defined_type (identifier) @constructs)))",
                 "(inheritance_specifier ancestor: (user_defined_type (identifier) @extends))"),
    "gdscript": ('((attribute . (identifier) @constructs (attribute_call (identifier) @method)) (#eq? @method "new"))',
                 "(extends_statement (type (identifier) @extends))"),
    "rust": ("(struct_expression name: (type_identifier) @constructs)", "(impl_item trait: (type_identifier) @implements)"),
    "d": ("(new_expression (type (identifier) @constructs))",),
    "vala": ("(new_instance (function_call identifier: (identifier) @constructs))",),
    "kotlin": ("(delegation_specifier (constructor_invocation (user_type (type_identifier) @extends)))",),
}
RELATIONS = {lang: {op for op in ("constructs", "extends", "implements")
                    if any("@" + op in pattern for pattern in patterns)}
             for lang, patterns in RELATION_QUERIES.items()}


def operation_gap(language, operation, note):
    if note == TAG_LIMIT and language in TAGGED_REFERENCES and operation in ("defines", "references"):
        return ""
    if note == TAG_LIMIT and operation in RELATIONS.get(language, ()):
        return ""
    if note == TAG_LIMIT and language in TAGGED_CALLS and operation in ("defines", "calls", "references"):
        return ""
    return note


def read_python(text, stem):
    """-> (units, structures, note): [(name, kind, line_start, line_end)] and [(structure, name, unit, line)]."""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError) as e:
        return [(stem, "file", 1, text.count("\n") + 1)], [], f"its parser could not read it: {e}"
    units, structures = [(stem, "module", 1, text.count("\n") + 1)], []

    def walk(node, unit, in_class):
        for child in ast.iter_child_nodes(node):
            here, inner = unit, in_class
            if isinstance(child, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                kind = "class" if isinstance(child, ast.ClassDef) else ("method" if in_class else "function")
                name = (unit + "." if unit != stem else "") + child.name
                first = min([child.lineno] + [d.lineno for d in child.decorator_list])
                units.append((name, kind, first, child.end_lineno))
                structures.append(("defines", child.name, name, child.lineno))
                if isinstance(child, ast.ClassDef):
                    for base in child.bases:
                        target = base.id if isinstance(base, ast.Name) else getattr(base, "attr", None)
                        if target:
                            structures.append(("extends", target, name, child.lineno))
                here, inner = name, isinstance(child, ast.ClassDef)
            elif isinstance(child, ast.Call):
                f = child.func
                target = f.id if isinstance(f, ast.Name) else getattr(f, "attr", None)
                if target:
                    structures.append(("calls", target, unit, child.lineno))
            elif isinstance(child, ast.Name):
                structures.append(("references", child.id, unit, child.lineno))
            elif isinstance(child, ast.Attribute):
                structures.append(("references", child.attr, unit, child.lineno))
            elif isinstance(child, ast.Assign) and unit == stem:
                for t in child.targets:
                    if isinstance(t, ast.Name):
                        units.append((t.id, "constant", child.lineno, child.end_lineno))
                        structures.append(("defines", t.id, t.id, child.lineno))
            walk(child, here, inner)

    walk(tree, stem, False)
    return units, sorted(set(structures)), ""

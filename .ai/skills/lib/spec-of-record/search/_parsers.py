"""Parsers for search."""

import languages
from . import _models as search_models
from . import _references as search_references
import functools
import io
import tokenize


def python_comment_lines(text):
    """-> the set of lines holding only a comment, read by Python's own tokenizer, so a string is never one."""
    out = set()
    try:
        for tok in tokenize.generate_tokens(io.StringIO(text).readline):
            if tok.type == tokenize.COMMENT and not tok.line[:tok.start[1]].strip():
                out.add(tok.start[0])
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return None
    return out
_PARSERS = {}


def tree_sitter_parser(language):
    from tree_sitter import Parser
    name = languages.canonical(language)
    if name not in _PARSERS:
        _PARSERS[name] = Parser(languages.pack().language_cache_only(name))
    return _PARSERS[name]

# Some grammars describe applications as lists, commands or clauses, without a call tag.
CALL_QUERIES = {
    "caddy": '(directive_reverse_proxy (network_address_optional_port) @name) @reference.host',
    "nginx": '((attribute (keyword) @key (value) (value) @name @reference.variable) '
             '(#eq? @key "set") (#match? @name "^[$]"))',
    "hyprlang": '((declaration value: (string_literal) @name) @reference.variable (#match? @name "^ *[$]"))',
    "bass": '((list . (symbol) @name) @reference.call (#not-any-of? @name "def" "defn" "defop"))',
    "hoon": '(gateCall . (name) @name) @reference.call',
    "ocamllex": '(named_regexp regexp: (regexp_name) @name @reference.regexp)',
    "razor": '(invocation_expression function: (identifier) @name) @reference.call',
    "slisp": '(apply_stmt . (symbol) @name) @reference.call',
    "xresources": '(define_directive value: (expansion) @name @reference.macro)',
    "basic": '(gosub_statement target: (line_number) @name) @reference.call',
    "bitbake": '(variable_expansion (identifier) @name) @reference.variable',
    "koka": '(opexpr (atom (name) @name) call: (arguments)) @reference.call',
    "menhir": '(producer (actual (symbol) @name)) @reference.rule',
    "nickel": '(applicative t1: (applicative) @name) @reference.call',
    "promela": '(expr "run" (aname (uname) @name)) @reference.call',
    "proverif": '(process_final_item (ident) @name) @reference.process',
    "unison": '(block_term . (regular_identifier) @name (regular_identifier)) @reference.call',
    "verilog": '(checker_instantiation (checker_identifier (simple_identifier) @name)) @reference.module',
    "latex": '(generic_command command: (command_name) @name) @reference.call',
    "scss": '(include_statement (identifier) @name) @reference.call',
    "typst": '(let value: (call item: (ident) @name)) @reference.call',
    "clojure": '((list_lit . (sym_lit) @name) @reference.call (#not-any-of? @name "def" "defn" "fn" "let"))',
    "elvish": '(command head: (identifier) @name) @reference.call',
    "fennel": '(list . (symbol) @name) @reference.call',
    "fish": '(command name: (word) @name) @reference.call',
    "fsharp": '(application_expression . (long_identifier_or_op) @name) @reference.call',
    "janet": '(tuple . (symbol) @name) @reference.call',
    "jq": '(query function: (funcname) @name) @reference.call',
    "lean": '(app fn: (identifier) @name) @reference.call',
    "nushell": '(command head: (cmd_identifier) @name) @reference.call',
    "picat": '(predicate_rule goal: (atom) @name) @reference.call',
    "prolog": '(infix_operator right: (atomic (atom) @name)) @reference.call',
    "purescript": '(exp_apply . (exp_name) @name) @reference.call',
    "racket": '((list . (symbol) @name) @reference.call (#not-any-of? @name "define" "let" "lambda" "quote"))',
    "reason": '(call_expression function: (value_identifier) @name) @reference.call',
    "rescript": '(call_expression function: (value_identifier) @name) @reference.call',
    "scheme": '((list . (symbol) @name) @reference.call (#not-any-of? @name "define" "let" "lambda" "quote"))',
    "sml": '(app_exp . (vid_exp) @name) @reference.call',
    "stan": '(function_statement name: (identifier) @name) @reference.call',
    "vhdl": '(procedure_call_statement procedure: (simple_name) @name) @reference.call',
    "xquery": '(function_call local: (identifier) @name) @reference.call',
    "zsh": '(command name: (command_name) @name) @reference.call',
}

# The provider may tag only the header, leaving calls outside their enclosing unit.
UNIT_QUERIES = {
    "glimmer": '(block_statement (block_statement_start (block_params (identifier) @name))) @definition.variable '
               '(path_expression (identifier) @name) @reference.variable',
    "kitty": '(keyboard_shortcut sequence: (key_sequence) @name) @definition.binding '
             '(launch command: (string) @name) @reference.command',
    "ghostty": '(keybind trigger: (keybind_trigger) @name) @definition.binding '
               '(keybind_action action_name: (action_name) @name) @reference.command',
    "tmux": '(environment_assignment name: (variable_name) @name) @definition.variable '
            '((environment_assignment value: (value) @name @reference.variable) (#match? @name "^[$]"))',
    "sparql": '(select_clause bound_variable: (var) @name) @definition.variable '
              '(select_clause . (var) @name @reference.variable)',
    "query": '(program (named_node (capture name: (identifier) @name))) @definition.capture '
             '(parameters (capture name: (identifier) @name)) @reference.capture',
    "regex": '(pattern (term (named_capturing_group (group_name) @name))) @definition.group '
             '(backreference_escape (group_name) @name) @reference.group',
    "alloy": '(attribute name: (identifier) @name) @definition.variable (expression (identifier) @name) @reference.variable',
    "tsql": '(expression_elem (as_column_alias (column_alias (id_) @name))) @definition.column '
            '(full_column_name (id_) @name) @reference.column',
    "foam": '(key_value keyword: (identifier) @name) @definition.variable (macro (identifier) @name) @reference.variable',
    "hocon": '(pair (path) @name) @definition.variable (substitution (path) @name) @reference.variable',
    "hurl": '(variable_definition (variable_name) @name) @definition.variable (expr (variable_name) @name) @reference.variable',
    "llvm_mir": '(basic_block (label (identifier) @name)) @definition.label (bb_ref) @name @reference.label',
    "qmldir": '((module_definition (command (keyword) @key (unit) @name)) @definition.module (#eq? @key "module")) '
              '((command (keyword) @key (unit) @name) @reference.module (#any-of? @key "depends" "import"))',
    "slim": '(element (attr_shortcuts (attr_shortcut_id (css_identifier) @name))) @definition.element '
            '(attr_shortcut_class (css_identifier) @name) @reference.class',
    "haml": '(tag (id) @name) @definition.element (class (class_name) @name) @reference.class',
    "ssh_config": '(host_declaration argument: (pattern) @name) @definition.host (parameter argument: (string) @name) @reference.host',
    "sxhkdrc": '(binding (hotkey) @name) @definition.binding (command) @name @reference.command',
    "corn": '(pair (path) @name) @definition.variable (input) @name @reference.variable',
    "cypher": '(node_pattern (variable) @name) @definition.variable (node_label (label_name) @name) @reference.label',
    "rasi": '(rule_set (selectors (id_selector widget: (identifier) @name))) @definition.class '
            '(reference_value name: (identifier) @name) @reference.variable',
    "tql": '(assignment left: (selector (field_selector (identifier) @name))) @definition.variable '
           '(call_expression (entity (identifier) @name)) @reference.call',
    "werk": '(let . (identifier) @name) @definition.variable (interpolation (exp (identifier) @name)) @reference.variable',
    "xml": '(elementdecl . (Name) @name) @definition.element (children (Name) @name) @reference.element',
    "agda": '(function (lhs . (_) @name)) @definition.function '
            '(rhs (expr . (_) @name (_))) @reference.call',
    "cylc": '(graph_string_content . (graph_task name: (task_name) @name)) @definition.task '
            '(graph_string_content (graph_arrow) . (graph_task name: (task_name) @name) @reference.task)',
    "baml": '(class_declaration name: (identifier) @name) @definition.class '
            '(type_path (identifier) @name) @reference.type',
    "gcode": '(o_word (number) @name) @definition.label '
             '((line (word (m_word (number) @cmd)) (word (parameter_word (parameter_identifier) @p (number) @name))) '
             '@reference.call (#eq? @cmd "98") (#eq? @p "P"))',
    "gotmpl": '(define_action name: (interpreted_string_literal) @name) @definition.template '
              '(template_action name: (interpreted_string_literal) @name) @reference.call',
    "htmldjango": '(paired_statement (tag_name) . (variable (variable_name) @name)) @definition.block '
                  '(paired_statement (variable) (variable (variable_name) @name @reference.variable))',
    "liquid": '(assignment_statement variable_name: (identifier) @name) @definition.variable '
              '(assignment_statement value: (identifier) @name @reference.variable)',
    "smali": '(class_definition (class_directive (class_identifier (identifier) @name))) @definition.class '
             '(super_directive (class_identifier (identifier) @name)) @reference.class',
    "souffle": '(monotonic_rule head: (atom relation: (qualified_name) @name)) @definition.rule '
               '(conjunction (atom relation: (qualified_name) @name)) @reference.rule',
    "typoscript": '(copy_line (identifier) @name) @definition.variable (copy_identifier) @name @reference.variable',
    "uxntal": '(subroutine (label (identifier) @name)) @definition.function '
              '(subroutine (identifier) @name @reference.call)',
    "vrl": '(assignment left: (assign_target (ident) @name)) @definition.variable '
           '(function_call function_name: (ident) @name) @reference.call',
    "abnf": '(rule . (rulename) @name) @definition.rule (element (rulename) @name) @reference.rule',
    "gpr": '(project_declaration name: (name) @name) @definition.project '
           '(project_declaration (string_literal) @name @reference.project)',
    "pug": '(mixin_definition (mixin_name) @name) @definition.function (tag (tag_name) @name) @reference.tag',
    "html": '((element (start_tag (attribute (attribute_name) @key (quoted_attribute_value (attribute_value) @name)))) '
            '@definition.element (#eq? @key "id")) '
            '((attribute (attribute_name) @key (quoted_attribute_value (attribute_value) @name)) '
            '@reference.class (#eq? @key "class"))',
    "css": '(rule_set (selectors (class_selector (class_name (identifier) @name)))) @definition.class '
           '((call_expression (function_name) @fn (arguments (plain_value) @name)) @reference.variable (#eq? @fn "var"))',
    "graphql": '(operation_definition (name) @name) @definition.function (field (name) @name) @reference.field',
    "dockerfile": '(from_instruction as: (image_alias) @name) @definition.stage '
                  '(image_spec name: (image_name) @name) @reference.image',
    "dot": '(source_file id: (id (identifier) @name)) @definition.graph '
           '(node_id (id (identifier) @name)) @reference.node',
    "linkerscript": '(assignment . (symbol) @name) @definition.variable '
                    '(assignment (symbol) (symbol) @name @reference.variable)',
    "tlaplus": '(operator_definition name: (identifier) @name) @definition.operator '
               '(identifier_ref) @name @reference.variable',
    "bpftrace": '(action_block (probes_list (probe function: (wildcard_identifier) @name))) @definition.function '
                '(call_expression function: (identifier) @name) @reference.call',
    "m68k": '(label name: (symbol) @name) @definition.label '
            '((instruction mnemonic: (instruction_mnemonic) @op operands: (operand_list (symbol) @name)) '
            '@reference.call (#match? @op "(?i)^(jsr|bsr)$"))',
    "nasm": '(source_line (label name: (word) @name)) @definition.label '
            '((actual_instruction instruction: (word) @op operands: (operands (operand (word) @name))) '
            '@reference.call (#match? @op "(?i)^call$"))',
    "x86asm": '(label (label_name (identifier) @name)) @definition.label '
              '((ins (mnemonic) @op (operand_args (operand (operand_ident) @name))) '
              '@reference.call (#match? @op "(?i)^callq?$"))',
    "gnuplot": '(def_func . (function name: (identifier) @name)) @definition.function '
               '(def_func (function) (function name: (identifier) @name) @reference.call)',
    "stan": '(function_definition (function_declarator name: (identifier) @name)) @definition.function',
    "cobol": '(program_definition (identification_division (program_name) @name)) @definition.module '
             '(call_statement x: (string) @name) @reference.call',
    "commonlisp": '(defun (defun_header function_name: (sym_lit) @name)) @definition.function '
                  '(list_lit . (sym_lit) @name) @reference.call',
    "r": '(binary_operator lhs: (identifier) @name rhs: (function_definition)) @definition.function '
         '(call function: (identifier) @name) @reference.call',
    "vim": '(function_definition (function_declaration name: (identifier) @name)) @definition.function '
           '(call_expression function: (identifier) @name) @reference.call',
    "fortran": '(subroutine (subroutine_statement name: (name) @name)) @definition.function '
               '(subroutine_call subroutine: (identifier) @name) @reference.call '
               '(function (function_statement name: (name) @name)) @definition.function '
               '(call_expression . (identifier) @name) @reference.call',
    "idris": '(function (lhs (funvar subject: (loname) @name))) @definition.function '
             '(rhs . (exp_name) @name (exp_name)) @reference.call',
    "forth": '(word_definition . (start_definition) . (word) @name) @definition.function '
             '(word_definition (word) (word) @name) @reference.call',
}
SIBLING_BODIES = {
    ("dart", "function_signature"): "function_body",
    ("dart", "method_signature"): "function_body",
    ("postscript", "literal"): "procedure",
    ("gn", "primary_expression"): "primary_expression",
    ("yul", "statement"): "statement",
}
LABEL_LANGUAGES = {"asm", "nasm", "m68k", "t32", "gcode", "batch"}

# the languages whose grammar puts a unit's body beside its header, not beneath it
SIBLING_LANGUAGES = {language for language, _ in SIBLING_BODIES}
TEMPLATES = ("template_string", "template_substitution")
QUOTED = ("interpreted_string_literal", "string", "string_literal")

# what one language's grammar has the walk of read_tree_sitter read otherwise than it reads every other's:
#   substitutes    a string's node and the node of the code within it, which alone is read
#   owner          a node owning the units beneath it, and the field naming what owns them
#   reads          the node types read though every other grammar's walk passes over them
#   unnamed        the node types whose `name` field names nothing
#   tagged_alone   whether a declaration is read by its tag alone, never by its node's type
#   receiver       the field holding what a method belongs to
#   quoted         the node types whose text is a name in quotes
#   named_above    a node, and the parent whose own tag already gives its name
#   bases          a class's node and the field holding what it extends
#   body_holds     the node a body beside its header opens with, no other being a body
DIFFERENCES = {
    "javascript": {"substitutes": TEMPLATES}, "typescript": {"substitutes": TEMPLATES}, "tsx": {"substitutes": TEMPLATES},
    "rust": {"owner": ("impl_item", "type")},
    "bitbake": {"reads": ("string",)}, "werk": {"reads": ("string",)},
    "r": {"unnamed": ("function_definition",)},  # its `name` field holds the keyword `function`, the binding naming it
    "gnuplot": {"tagged_alone": True},
    "go": {"receiver": "receiver"},
    "cobol": {"quoted": QUOTED}, "gotmpl": {"quoted": QUOTED}, "gpr": {"quoted": QUOTED},
    "dart": {"named_above": ("function_signature", "method_signature")},
    "python": {"bases": ("class_definition", "superclasses")},
    "gn": {"body_holds": "block"}, "yul": {"body_holds": "block"},
}


@functools.lru_cache(maxsize=256)
def compiled_queries(language, grammar):
    """Share compiled patterns across files. Each traversal gets its own cursor."""
    from tree_sitter import Query
    from tree_sitter_language_pack import get_tags_query
    query = UNIT_QUERIES.get(language) or get_tags_query(languages.canonical(language))
    if language in ("angular", "astro", "blade", "heex", "superhtml", "svelte", "vue"):
        elements = UNIT_QUERIES["html"].replace("(element ", "(tag ") if language == "heex" else UNIT_QUERIES["html"]
        query = (query or "") + "\n" + elements
    elif language == "styled":
        query = UNIT_QUERIES["css"]
    if language in CALL_QUERIES:
        query = (query or "") + "\n" + CALL_QUERIES[language]
    relations = search_references.RELATION_QUERIES.get(language)
    return (Query(grammar, query) if query else None,
            Query(grammar, "\n".join(relations)) if relations else None)


def tag_roles(language, tree):
    """Index captures by node, keeping a role's own name separate from names in its body."""
    from tree_sitter import QueryCursor
    query, relations = compiled_queries(language, tree_sitter_parser(language).language)
    if query is None:
        return {}, "no bundled tag query"
    roles = {}
    for _, match in QueryCursor(query).matches(tree.root_node):
        for key, nodes in match.items():
            if not key.startswith(("definition.", "reference.")):
                continue
            for node in nodes:
                for name in match.get("name", ()):
                    if node.start_byte <= name.start_byte and name.end_byte <= node.end_byte:
                        roles.setdefault(node.id, []).append((key, name))
    if relations is not None:
        for role, nodes in QueryCursor(relations).captures(tree.root_node).items():
            if role in search_references.RELATIONS[language]:
                for name in nodes:
                    roles.setdefault(name.id, []).append((role, name))
    # Some queries match both a function signature and a call at the same identifier.
    # Compare source spans so recursive calls elsewhere in the body survive.
    definitions = {(name.start_byte, name.end_byte) for entries in roles.values()
                   for role, name in entries if role.startswith("definition.")}
    for key, entries in roles.items():
        if language == "batch" and any(role == "reference.label" for role, _ in entries):
            entries = [(role, name) for role, name in entries if role != "definition.label"]
        roles[key] = [(role, name) for role, name in sorted(entries, key=lambda entry: entry[0])
                      if role != "reference.call" or (name.start_byte, name.end_byte) not in definitions]
    return roles, ""


def read_units(text, stem, language):
    return indexed_units(text, stem, language)[0]


def indexed_units(text, stem, language):
    """Return the reading and whether reusing it depends on an external parser."""
    if language == "python":
        units, structures, note = search_references.read_python(text, stem)
        if not note:
            return (units, structures, "", python_comment_lines(text)), False
    try:
        parsed = read_tree_sitter(text, stem, language)
        if language == "python" and parsed[2]:
            return (parsed[0], parsed[1], f"Python syntax version gap: {note}. {parsed[2]}", parsed[3]), True
        return parsed, True
    except Exception as error:
        why = "syntax version unsupported by native Python, " if language == "python" else ""
        return ([(stem, "file", 1, text.count("\n") + 1)], [],
                why + f"{language} parser unavailable: {search_models.squeeze(str(error))}", None), True


def read_tree_sitter(text, stem, language):
    """-> (units, structures, note, comment lines) for a file in a language tree-sitter parses."""
    if language == "csharp":
        language = "c_sharp"
    spec, differs = search_references.TREE_SITTER.get(language, search_references.TREE_SITTER["typescript"]), DIFFERENCES.get(language, {})
    source = text.encode("utf-8")
    tree = tree_sitter_parser(language).parse(source)
    roles, gap = {}, ""
    if language not in search_references.TREE_SITTER:
        try:
            roles, gap = tag_roles(language, tree)
        except Exception as error:
            gap = "tag query failed: " + search_models.squeeze(str(error))
        gap = gap or search_references.TAG_LIMIT
    units, structures, comments = [(stem, "module", 1, text.count("\n") + 1)], [], set()

    def word(node):
        return source[node.start_byte:node.end_byte].decode("utf-8", "replace").strip()

    def last_name(node):
        """-> the name a callee or a type is written with: its last identifier."""
        if node is None:
            return None
        if node.type in spec["names"]:
            return word(node)
        found = None
        for child in node.children:
            if child.type in spec["skip"] or child.type in ("arguments", "argument_list", "type_arguments", "type_argument_list"):
                continue
            found = last_name(child) or found
        return found

    def walk(node, unit):
        here = unit
        owner, named_by = differs.get("owner", (None, None))
        if node.type == owner:
            here = last_name(node.child_by_field_name(named_by)) or unit
        if node.type == "comment" or node.type.endswith("_comment"):
            for n in range(node.start_point[0] + 1, node.end_point[0] + 2):
                comments.add(n)
            return
        string, code_within = differs.get("substitutes", (None, None))
        if node.type == string:
            for part in node.named_children:
                if part.type == code_within:
                    walk(part, here)
            return
        if node.type in spec["skip"] and node.type not in differs.get("reads", ()):
            return
        declared = spec["unit"].get(node.type)
        if node.type == "variable_declarator":
            value = node.child_by_field_name("value")
            if value and value.type in ("arrow_function", "function_expression", "generator_function"):
                declared = "function"
        name_node = None if node.type in differs.get("unnamed", ()) else node.child_by_field_name("name")
        if not declared and not differs.get("tagged_alone") and node.type in (
                "function_definition", "function_item", "method_declaration", "function_declaration",
                "class_definition", "struct_item", "function"):
            declared = {"class_definition": "class", "method_declaration": "method"}.get(node.type, "function")
        if declared and name_node is not None:
            receiver = node.child_by_field_name(differs["receiver"]) if "receiver" in differs else None
            owner = last_name(receiver) if receiver else unit if unit != stem else None
            here = (owner + "." if owner else "") + word(name_node)
            units.append((here, declared, node.start_point[0] + 1, node.end_point[0] + 1))
            structures.append(("defines", word(name_node), here, name_node.start_point[0] + 1))
        entries = roles.get(node.id, ())
        for role, tag in entries:
            symbol, line = word(tag), tag.start_point[0] + 1
            if tag.type in differs.get("quoted", ()):
                symbol = symbol.strip("\"'")
            if role in search_references.RELATIONS.get(language, ()):
                structures.append((role, symbol, here, line))
            elif node.parent is not None and (node.type, node.parent.type) == differs.get("named_above"):
                continue
            elif role.startswith("definition.") and here == unit:
                here = (unit + "." if unit != stem else "") + symbol
                units.append((here, role.split(".")[1], node.start_point[0] + 1, node.end_point[0] + 1))
                structures.append(("defines", symbol, here, line))
            elif role.startswith("reference."):
                structures.append(("references", symbol, here, line))
                if role == "reference.call":
                    structures.append(("calls", symbol, here, line))
        extending, field_of_bases = differs.get("bases", (None, None))
        if node.type == extending:
            bases = node.child_by_field_name(field_of_bases)
            for base in bases.named_children if bases else ():
                if base.type != "keyword_argument" and (target := last_name(base)):
                    structures.append(("extends", target, here, base.start_point[0] + 1))
        call_kind, field = search_references.EXTRA_CALLS.get(language, spec["call"])
        if node.type == call_kind:
            callee = node.child_by_field_name(field)
            target = word(callee) if language in search_references.EXTRA_CALLS and callee else last_name(callee)
            if target:
                structures.append(("calls", target, unit, node.start_point[0] + 1))
                if language in search_references.EXTRA_CALLS:
                    structures.append(("references", target, unit, callee.start_point[0] + 1))
        if node.type == spec["new"][0]:
            target = last_name(node.child_by_field_name(spec["new"][1]))
            if target:
                structures.append(("constructs", target, unit, node.start_point[0] + 1))
        for structure in ("extends", "implements"):
            if node.type in spec[structure]:
                for child in node.named_children:
                    target = last_name(child)
                    if target:
                        structures.append((structure, target, unit, node.start_point[0] + 1))
        if node.type in spec["names"]:
            structures.append(("references", word(node), unit, node.start_point[0] + 1))
        # Where a body stands beside its header, keep ownership local to this
        # sibling list and close it at the next label or the end of the paired body.
        if language not in LABEL_LANGUAGES and language not in SIBLING_LANGUAGES:
            for child in node.children:
                walk(child, here)
            return
        sibling_owner, body, label = None, None, None
        for child in node.children:
            if language in LABEL_LANGUAGES and any(
                    role == "definition.label" for role, _ in roles.get(child.id, ())):
                sibling_owner, label = None, None
            start = len(units)
            walk(child, sibling_owner if sibling_owner and (not body or child.type == body) else here)
            if label is not None and child.is_named and not child.type.endswith("comment"):
                units[label] = (*units[label][:3], child.end_point[0] + 1)
            if child.type == body:
                sibling_owner, body = None, None
            if len(units) > start:
                if language in LABEL_LANGUAGES and units[start][1] == "label":
                    sibling_owner = units[start][0]
                    label = start
                elif (language, child.type) in SIBLING_BODIES:
                    body = SIBLING_BODIES[language, child.type]
                    following = child.next_named_sibling
                    if following and following.type == body and ("body_holds" not in differs or
                            following.named_children and following.named_children[0].type == differs["body_holds"]):
                        sibling_owner = units[start][0]
                        units[start] = (*units[start][:3], following.end_point[0] + 1)

    walk(tree.root_node, stem)
    note = "its parser met text it could not read, and what it read is listed" if tree.root_node.has_error else gap
    return units, sorted(set(structures)), note, comments

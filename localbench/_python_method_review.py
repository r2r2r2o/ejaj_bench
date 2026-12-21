"""Ograniczone kontrole jawnej składni metod wymaganych w zadaniach Python."""
import ast


def uses_builtin_modular_inverse(code: str) -> bool:
    """Rozpoznaj jawne użycie trójargumentowego `pow` z ujemnym wykładnikiem."""
    try:
        nodes = list(ast.walk(ast.parse(code)))
    except SyntaxError:
        return False
    names = {'pow'}
    modules = {'builtins'}
    for node in nodes:
        if isinstance(node, ast.ImportFrom) and node.module == 'builtins' and node.level == 0:
            names.update(alias.asname or alias.name for alias in node.names if alias.name == 'pow')
        elif isinstance(node, ast.Import):
            modules.update(alias.asname or alias.name for alias in node.names if alias.name == 'builtins')
    for call in nodes:
        if not isinstance(call, ast.Call):
            continue
        method = call.func
        direct = isinstance(method, ast.Name) and method.id in names
        qualified = (isinstance(method, ast.Attribute) and method.attr == 'pow'
                     and isinstance(method.value, ast.Name) and method.value.id in modules)
        if not (direct or qualified):
            continue
        keywords = {kw.arg: kw.value for kw in call.keywords}
        exponent = call.args[1] if len(call.args) >= 2 else keywords.get('exp')
        has_modulus = len(call.args) >= 3 or 'mod' in keywords
        if (has_modulus and isinstance(exponent, ast.UnaryOp) and isinstance(exponent.op, ast.USub)
                and isinstance(exponent.operand, ast.Constant)
                and type(exponent.operand.value) is int and exponent.operand.value > 0):
            return True
    return False


def heapq_call_in_top_k(code: str) -> bool:
    """Rozpoznaje jawne importy i wywołania API heapq w funkcji top_k.

    Jest to kontrola statyczna, nie dowód, że dana ścieżka wykonuje wywołanie.
    Rozpoznaje niektóry oczywisty martwy kod; warunki ogólne pozostają nieznane.
    Dynamiczne importy i aliasy przypisywane po imporcie nie są obsługiwane.
    """
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return False
    funcs = {'nlargest', 'nsmallest', 'heapify', 'heappush', 'heappop', 'heapreplace', 'heappushpop', 'merge'}

    def scope_nodes(root):
        # Walk a namespace but do not descend into nested functions/classes.
        def walk(n):
            yield n
            if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.Lambda,ast.ClassDef)):
                return
            for child in ast.iter_child_nodes(n):
                yield from walk(child)
        for stmt in root.body:
            yield from walk(stmt)

    def bindings(nodes, params=()):
        module_imports=set()
        call_imports={}
        rebound=set(params)
        for node in nodes:
            if isinstance(node,ast.Name) and isinstance(node.ctx,(ast.Store,ast.Del)):
                rebound.add(node.id)
            elif isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)):
                rebound.add(node.name)
            elif isinstance(node,ast.Import):
                for a in node.names:
                    name=a.asname or a.name.split('.')[0]
                    if a.name=='heapq': module_imports.add(name)
                    else: rebound.add(name)
            elif isinstance(node,ast.ImportFrom):
                for a in node.names:
                    name=a.asname or a.name
                    if node.module=='heapq' and node.level==0 and a.name in funcs:
                        call_imports.setdefault(name,set()).add(a.name)
                    else: rebound.add(name)
        # Distinct APIs sharing a local alias are ambiguous, as is a name
        # imported both as a module and a function.
        rebound.update(name for name,imports in call_imports.items() if len(imports)!=1 or name in module_imports)
        return module_imports,call_imports,rebound

    global_nodes=list(scope_nodes(tree))
    def evaluated_nodes(body):
        # Definition defaults, decorators, bases and class bodies are evaluated
        # during module/class initialization; function bodies and lambda bodies
        # are not. Nested class scope is only approximated conservatively.
        def walk(node):
            yield node
            if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)):
                for expr in node.decorator_list+node.args.defaults:
                    yield from walk(expr)
                for expr in node.args.kw_defaults:
                    if expr is not None: yield from walk(expr)
                return
            if isinstance(node,ast.Lambda):
                for expr in node.args.defaults:
                    yield from walk(expr)
                for expr in node.args.kw_defaults:
                    if expr is not None: yield from walk(expr)
                return
            if isinstance(node,ast.If) and isinstance(node.test,ast.Constant):
                yield from walk(node.test)
                yield from block(node.body if node.test.value else node.orelse)
                return
            if isinstance(node,(ast.Module,ast.ClassDef)):
                if isinstance(node,ast.ClassDef):
                    for expr in node.decorator_list+node.bases:
                        yield from walk(expr)
                    for kw in node.keywords: yield from walk(kw.value)
                yield from block(node.body)
                return
            for child in ast.iter_child_nodes(node):
                yield from walk(child)
        def block(statements):
            for statement in statements:
                yield from walk(statement)
                if isinstance(statement,(ast.Return,ast.Raise,ast.Break,ast.Continue)):
                    break
        yield from block(body)
    initial_nodes=list(evaluated_nodes(tree.body))
    global_modules,global_calls,global_rebound=bindings(global_nodes)
    def live_nodes(node, top_function=False):
        # Wąska analiza przepływu: nie odwiedzaj nigdy wywołanych definicji,
        # gałęzi o stałym fałszu ani kodu po bezwarunkowym return/raise.
        # Nie rozstrzyga ogólnych warunków ani rzeczywistego wpływu wyniku.
        local_nodes=list(scope_nodes(node))
        args=node.args
        params=[a.arg for a in args.posonlyargs+args.args+args.kwonlyargs]
        if args.vararg: params.append(args.vararg.arg)
        if args.kwarg: params.append(args.kwarg.arg)
        modules,calls,_=apis_for_scope(node)
        # Discarded calls to the unshadowed zero-argument dictionary builtins
        # cannot themselves expose their result. Only exempt the standalone
        # spelling; aliases, writes to builtins, reflection and value-consuming
        # calls remain unknown. This excludes no-argument evaluation effects.
        dict_builtins={'locals','globals','vars'}
        tree_nodes=list(ast.walk(tree))
        builtins_access=any(isinstance(x,ast.Import) and any(a.name=='builtins' for a in x.names)
                            or isinstance(x,ast.ImportFrom) and x.module=='builtins'
                            for x in tree_nodes)
        shadowed={name for name in dict_builtins if any(
            isinstance(x,ast.Name) and x.id==name and isinstance(x.ctx,(ast.Store,ast.Del))
            or isinstance(x,ast.arg) and x.arg==name
            or isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)) and x.name==name
            or isinstance(x,(ast.Import,ast.ImportFrom)) and any((a.asname or a.name.split('.')[0])==name for a in x.names)
            for x in tree_nodes)}
        def discarded_builtin_dict_call(x):
            if builtins_access or not isinstance(x,ast.Name) or x.id not in dict_builtins or x.id in shadowed: return False
            call=parents.get(x)
            if not (isinstance(call,ast.Call) and call.func is x and not call.args and not call.keywords):
                return False
            parent=parents.get(call)
            if isinstance(parent,ast.Expr): return True
            # Simple local assignment whose name is never read, deleted,
            # captured, parameter-bound, global or nonlocal. Any *other*
            # reflective operation still disables the simplification.
            if (isinstance(parent,ast.Assign) and parent.value is call and len(parent.targets)==1
                and isinstance(parent.targets[0],ast.Name)):
                target=parent.targets[0].id
                # One additional safe pattern: a direct `locals()`/`vars()`
                # snapshot immediately after assigning a local, followed by a
                # discarded lookup of that exact key. The ordinary builtin
                # returns a dict and the preceding assignment establishes the
                # key, so this lookup cannot select the result or raise a
                # missing-key error in ordinary straight-line execution.
                if x.id in {'locals','vars'} and parent in node.body:
                    i=node.body.index(parent)
                    if i>0 and i+1<len(node.body):
                        prev=node.body[i-1]; after=node.body[i+1]
                        if (isinstance(prev,ast.Assign) and len(prev.targets)==1
                            and isinstance(prev.targets[0],ast.Name)
                            and prev.targets[0].id!=target and isinstance(after,ast.Expr)
                            and isinstance(after.value,ast.Subscript)
                            and isinstance(after.value.value,ast.Name) and after.value.value.id==target
                            and isinstance(after.value.slice,ast.Constant)
                            and after.value.slice.value==prev.targets[0].id
                            and not any(isinstance(n,(ast.Global,ast.Nonlocal)) and
                                (target in n.names or prev.targets[0].id in n.names) for n in tree_nodes)
                            and not any(isinstance(n,ast.arg) and n.arg==target for n in tree_nodes)
                            and not any(isinstance(n,ast.Name) and n.id==target
                                and n is not parent.targets[0] and n is not after.value.value
                                for n in tree_nodes)
                            and not any(isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)) and n.name==target
                                or isinstance(n,(ast.Import,ast.ImportFrom)) and any((a.asname or a.name.split('.')[0])==target for a in n.names)
                                for n in tree_nodes)):
                            return True
                return (target not in dict_builtins and not any(
                    isinstance(n,ast.Name) and n.id==target and n is not parent.targets[0]
                    or isinstance(n,ast.arg) and n.arg==target
                    or isinstance(n,(ast.Global,ast.Nonlocal)) and target in n.names
                    or isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)) and n.name==target
                    or isinstance(n,(ast.Import,ast.ImportFrom)) and any((a.asname or a.name.split('.')[0])==target for a in n.names)
                    for n in tree_nodes))
            return False
        introspection=any(isinstance(x,ast.Name) and x.id in {'locals','globals','vars','eval','exec','__builtins__','__import__'}
                          and not discarded_builtin_dict_call(x)
                          or isinstance(x,ast.Attribute) and x.attr in {'_getframe','currentframe','f_locals','f_globals'}
                          for x in ast.walk(tree))
        pure_lists=set()
        if not introspection:
            for assign in local_nodes:
                if not (isinstance(assign,ast.Assign) and len(assign.targets)==1
                        and isinstance(assign.targets[0],ast.Name) and isinstance(assign.value,ast.Call)):
                    continue
                name=assign.targets[0].id; f=assign.value.func
                if name in params or sum(isinstance(x,ast.Name) and x.id==name and isinstance(x.ctx,(ast.Store,ast.Del)) for x in local_nodes)!=1:
                    continue
                if (isinstance(f,ast.Attribute) and isinstance(f.value,ast.Name)
                    and f.value.id in modules and f.attr in {'nlargest','nsmallest'}
                    or isinstance(f,ast.Name) and calls.get(f.id) in {'nlargest','nsmallest'}):
                    pure_lists.add(name)
        def safe_builtin(name):
            return not builtins_access and not any(
                isinstance(x,ast.Name) and x.id==name and isinstance(x.ctx,(ast.Store,ast.Del))
                or isinstance(x,ast.arg) and x.arg==name
                or isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)) and x.name==name
                or isinstance(x,(ast.Import,ast.ImportFrom)) and any((a.asname or a.name.split('.')[0])==name or a.name=='*' for a in x.names)
                for x in tree_nodes)
        safe_bool=safe_builtin('bool'); safe_len=safe_builtin('len'); safe_list=safe_builtin('list')
        def native_integer(expr):
            return isinstance(expr,ast.Constant) and type(expr.value) is int
        def literal_integer(expr):
            # Dokładne składanie stałych wyrażeń arytmetycznych na literałach
            # int (np. (0-1), 2*3+1) w semantyce operatorów Pythona. Wynik jest
            # zawsze dokładny albo nieznany (None); nieznane oznacza
            # konserwatywny brak uproszczenia, nigdy fałszywe przycięcie.
            # Limity (głębokość, potęga, długość bitowa) chronią analizator
            # przed DoS typu 2**2**20 w kodzie kandydata (F0250 v70).
            def fold(node, depth):
                if depth > 64:
                    return None
                if native_integer(node):
                    return node.value
                if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
                    val = fold(node.operand, depth + 1)
                    if val is None:
                        return None
                    return val if isinstance(node.op, ast.UAdd) else -val
                if isinstance(node, ast.BinOp) and isinstance(
                        node.op, (ast.Add, ast.Sub, ast.Mult, ast.FloorDiv, ast.Mod, ast.Pow)):
                    left = fold(node.left, depth + 1)
                    right = fold(node.right, depth + 1)
                    if left is None or right is None:
                        return None
                    try:
                        if isinstance(node.op, ast.Add):
                            val = left + right
                        elif isinstance(node.op, ast.Sub):
                            val = left - right
                        elif isinstance(node.op, ast.Mult):
                            val = left * right
                        elif isinstance(node.op, ast.FloorDiv):
                            if right == 0:
                                return None
                            val = left // right
                        elif isinstance(node.op, ast.Mod):
                            if right == 0:
                                return None
                            val = left % right
                        else:
                            if right < 0 or right > 1024 or abs(left) > 10 ** 6:
                                return None
                            val = left ** right
                    except ArithmeticError:
                        return None
                    if type(val) is not int or val.bit_length() > 4096:
                        return None
                    return val
                return None
            return fold(expr, 0)
        def native_list_view(expr):
            if isinstance(expr,ast.Name):
                return expr.id in pure_lists
            if isinstance(expr,ast.Call) and not expr.keywords:
                if (not expr.args and isinstance(expr.func,ast.Attribute) and expr.func.attr=='copy'):
                    return native_list_view(expr.func.value)
                if (safe_list and isinstance(expr.func,ast.Name) and expr.func.id=='list' and len(expr.args)==1):
                    return native_list_view(expr.args[0])
            if not (isinstance(expr,ast.Subscript) and isinstance(expr.ctx,ast.Load)
                    and isinstance(expr.slice,ast.Slice)):
                return False
            sl=expr.slice
            if not all(bound is None or literal_integer(bound) is not None for bound in (sl.lower,sl.upper,sl.step)):
                return False
            return (sl.step is None or literal_integer(sl.step) != 0) and native_list_view(expr.value)
        def safe_condition(test):
            # Narrow no-side-effect subset for a native nlargest/nsmallest
            # result: exact list binding, literals, simple containers, identity,
            # boolean operators, and unshadowed bool/len. No comparisons that
            # invoke user-defined equality, attribute lookups or unknown calls.
            if isinstance(test,ast.Name): return test.id in pure_lists
            if isinstance(test,ast.Constant): return True
            if isinstance(test,(ast.List,ast.Tuple)):
                return all(safe_condition(x) for x in test.elts)
            if isinstance(test,ast.UnaryOp) and isinstance(test.op,ast.Not):
                return safe_condition(test.operand)
            if isinstance(test,ast.BoolOp) and isinstance(test.op,(ast.And,ast.Or)):
                return all(safe_condition(x) for x in test.values)
            if isinstance(test,ast.Compare) and len(test.ops)==1 and isinstance(test.ops[0],(ast.Is,ast.IsNot)):
                return safe_condition(test.left) and len(test.comparators)==1 and safe_condition(test.comparators[0])
            # Comparing the built-in length of a known native heapq result
            # with an integer literal cannot invoke candidate-defined equality
            # or ordering. Do not generalize to comparisons of the list itself,
            # arbitrary objects, chained comparisons, or a shadowed len.
            if (isinstance(test,ast.Compare) and len(test.ops)==1 and len(test.comparators)==1
                and isinstance(test.ops[0],(ast.Lt,ast.LtE,ast.Gt,ast.GtE,ast.Eq,ast.NotEq))):
                left,right=test.left,test.comparators[0]
                def native_length(expr):
                    return (safe_len and isinstance(expr,ast.Call) and isinstance(expr.func,ast.Name)
                            and expr.func.id=='len' and len(expr.args)==1 and not expr.keywords
                            and isinstance(expr.args[0],ast.Name) and expr.args[0].id in pure_lists)
                def int_literal(expr):
                    return isinstance(expr,ast.Constant) and type(expr.value) is int
                return native_length(left) and int_literal(right) or int_literal(left) and native_length(right)
            if (isinstance(test,ast.Call) and isinstance(test.func,ast.Name)
                and len(test.args)==1 and not test.keywords):
                arg=test.args[0]
                if test.func.id=='bool' and safe_bool: return safe_condition(arg)
                if test.func.id=='len' and safe_len:
                    return (isinstance(arg,ast.Name) and arg.id in pure_lists
                            or isinstance(arg,(ast.List,ast.Tuple)) and safe_condition(arg))
            return False
        def block(stmts):
            for stmt in stmts:
                yield from walk(stmt)
                if isinstance(stmt, (ast.Return, ast.Raise, ast.Break, ast.Continue)):
                    break
        def walk(part):
            yield part
            if isinstance(part, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
                return
            # An empty native list is false, a nonempty one is true: both
            # outcomes of `native_list and []` are empty lists. Keep unknown
            # operands intact because their truth testing may have effects.
            if (isinstance(part,ast.BoolOp) and isinstance(part.op,ast.And)
                and len(part.values)==2 and native_list_view(part.values[0])
                and isinstance(part.values[1],ast.List) and not part.values[1].elts):
                return
            # A native list multiplied by a nonpositive literal integer is
            # empty. Unknown objects or dynamic operands can have effects.
            if isinstance(part,ast.BinOp) and isinstance(part.op,ast.Mult):
                def nonpositive_literal(value):
                    number=literal_integer(value)
                    return number is not None and number<=0
                if (nonpositive_literal(part.left) and native_list_view(part.right)
                    or native_list_view(part.left) and nonpositive_literal(part.right)):
                    return
            # Narrow slices that are provably empty on an unambiguously bound
            # native heapq list: [:0], [N:N], ordered same-sign bounds and
            # [len(r):] with literal nonzero strides where applicable. Unknown
            # bounds/strides and shadowed len are not simplified; reflection
            # disables the native-list assumption above.
            if (isinstance(part,ast.Subscript) and isinstance(part.ctx,ast.Load)
                and isinstance(part.slice,ast.Slice)):
                sl=part.slice
                step = 1 if sl.step is None else literal_integer(sl.step)
                lower=literal_integer(sl.lower); upper=literal_integer(sl.upper)
                equal_bounds = lower is not None and upper is not None and lower==upper
                starts_at_end = (safe_len and sl.upper is None and isinstance(part.value,ast.Name)
                    and isinstance(sl.lower,ast.Call) and isinstance(sl.lower.func,ast.Name) and sl.lower.func.id=='len'
                    and not sl.lower.keywords and len(sl.lower.args)==1
                    and isinstance(sl.lower.args[0],ast.Name) and sl.lower.args[0].id==part.value.id)
                starts_zero = step is not None and step>0 and sl.lower is None and upper is not None and upper==0
                # Same-sign literal bounds retain their relative order under
                # normalisation/clipping for any list length. A mixed-sign
                # pair may change order as the length changes; leave unknown.
                same_sign = (lower is not None and upper is not None and
                    ((lower>=0 and upper>=0) or (lower<0 and upper<0)))
                ordered_empty = (step is not None and step != 0 and same_sign and
                    (step>0 and lower>=upper or step<0 and lower<=upper))
                # A positive stride cannot reach anything before stop 0;
                # a negative stride cannot start beyond stop -1 (the last
                # element) when its literal start is nonnegative.
                edge_empty = (step is not None and lower is not None and upper is not None and
                    (step>0 and upper==0 or step<0 and lower>=0 and upper==-1))
                if (step is not None and step != 0 and native_list_view(part.value)
                    and (equal_bounds or step>0 and starts_at_end or starts_zero or ordered_empty or edge_empty)):
                    return
            # k oznacza liczbę elementów. Dla dodatniego k wybrane proste
            # warunki są zawsze fałszywe; nie zakładamy tego w helperach, gdzie
            # argument może być przekształcony przed wywołaniem.
            if (top_function and isinstance(part, ast.If)
                and isinstance(part.test, ast.Compare) and len(part.test.ops)==1
                and len(part.test.comparators)==1):
                left=part.test.left; right=part.test.comparators[0]; op=part.test.ops[0]
                nonpositive = (isinstance(left,ast.Name) and left.id=='k'
                    and isinstance(right,ast.Constant) and type(right.value) is int and right.value==0
                    and isinstance(op,(ast.Lt,ast.LtE,ast.Eq)))
                reversed_nonpositive = (isinstance(right,ast.Name) and right.id=='k'
                    and isinstance(left,ast.Constant) and type(left.value) is int and left.value==0
                    and isinstance(op,(ast.Gt,ast.GtE,ast.Eq)))
                if nonpositive or reversed_nonpositive:
                    yield from walk(part.test)
                    yield from block(part.orelse)
                    return
            # Wynik standardowego nlargest/nsmallest jest listą: sprawdzenie
            # jej prawdziwości nie wywołuje dowolnego __bool__. Obie identyczne
            # gałęzie albo jawna tautologia `r or not r` nie przenoszą warunku
            # do wyniku. Ograniczamy się do pojedynczego wiązania bez znanej
            # introspekcji; nie jest to dowód dla dynamicznych modyfikacji.
            if isinstance(part,ast.IfExp):
                if (safe_condition(part.test)
                    and ast.dump(part.body,include_attributes=False)==ast.dump(part.orelse,include_attributes=False)):
                    yield from walk(part.body)
                    return
                # len(native_list) is non-negative. Only simplify four exact
                # comparisons against zero; unknown calls, rebound len and
                # non-native/unknown values retain their original branches.
                cmp = part.test
                if (safe_len and isinstance(cmp,ast.Compare) and len(cmp.ops)==1
                    and len(cmp.comparators)==1):
                    left,right=cmp.left,cmp.comparators[0]
                    def native_length(expr):
                        return (isinstance(expr,ast.Call) and isinstance(expr.func,ast.Name)
                                and expr.func.id=='len' and len(expr.args)==1 and not expr.keywords
                                and isinstance(expr.args[0],ast.Name) and expr.args[0].id in pure_lists)
                    def zero(expr):
                        return isinstance(expr,ast.Constant) and type(expr.value) is int and expr.value==0
                    always_true = (native_length(left) and zero(right) and isinstance(cmp.ops[0],ast.GtE)
                                   or zero(left) and native_length(right) and isinstance(cmp.ops[0],ast.LtE))
                    always_false = (native_length(left) and zero(right) and isinstance(cmp.ops[0],ast.Lt)
                                    or zero(left) and native_length(right) and isinstance(cmp.ops[0],ast.Gt))
                    if always_true or always_false:
                        yield from walk(part.body if always_true else part.orelse)
                        return
                cond=part.test
                if (isinstance(cond,ast.BoolOp) and isinstance(cond.op,ast.Or) and len(cond.values)==2
                    and isinstance(cond.values[0],ast.Name) and cond.values[0].id in pure_lists
                    and isinstance(cond.values[1],ast.UnaryOp) and isinstance(cond.values[1].op,ast.Not)
                    and isinstance(cond.values[1].operand,ast.Name)
                    and cond.values[1].operand.id==cond.values[0].id):
                    yield from walk(part.body)
                    return
            # The statement form of identical branches is also independent
            # of a side-effect-free condition, but only for an immediately
            # preceding direct assignment to a recognized native result. This
            # avoids assuming definite assignment across arbitrary control flow.
            if isinstance(part,ast.If) and part in node.body and part.orelse:
                i=node.body.index(part)
                prev=node.body[i-1] if i else None
                if (isinstance(prev,ast.Assign) and len(prev.targets)==1
                    and isinstance(prev.targets[0],ast.Name)
                    and prev.targets[0].id in pure_lists
                    and all(x.id in {prev.targets[0].id,'bool','len'}
                            for x in ast.walk(part.test) if isinstance(x,ast.Name))
                    and safe_condition(part.test)
                    and ast.dump(ast.Module(body=part.body,type_ignores=[]),include_attributes=False)
                        == ast.dump(ast.Module(body=part.orelse,type_ignores=[]),include_attributes=False)):
                    yield from block(part.body)
                    return
            # Odczyt samej nazwy w gałęzi bez efektu nie przenosi wyniku
            # do odpowiedzi. Innych testów i ciał nie upraszczamy.
            if (isinstance(part,ast.If) and isinstance(part.test,ast.Name)
                and all(isinstance(x,ast.Pass) for x in part.body)
                and all(isinstance(x,ast.Pass) for x in part.orelse)):
                return
            # Standalone print of names, literals or len(name) is diagnostic output, not
            # a data dependency of the return value. Do not simplify when the
            # print/len names may be rebound or when evaluating arguments can call
            # arbitrary code. This does not model custom stdout/__str__ effects.
            if (isinstance(part,ast.Expr) and isinstance(part.value,ast.Call)
                and isinstance(part.value.func,ast.Name) and part.value.func.id=='print'
                and not print_shadowed and not part.value.keywords
                and all(isinstance(a,(ast.Name,ast.Constant)) or (
                    not len_shadowed and isinstance(a,ast.Call) and
                    isinstance(a.func,ast.Name) and a.func.id=='len' and
                    len(a.args)==1 and isinstance(a.args[0],ast.Name) and not a.keywords)
                    for a in part.value.args)):
                return
            # Wąski przypadek standardowego modułu logging: samodzielny zapis
            # z prostymi argumentami nie używa listy jako wyniku. Rebinding,
            # konfiguracja modułu i złożone argumenty czynią przypadek nieznanym.
            # Moduł/handlery mogą być też modyfikowane dynamicznie w runtime.
            if (isinstance(part,ast.Expr) and isinstance(part.value,ast.Call)
                and isinstance(part.value.func,ast.Attribute)
                and isinstance(part.value.func.value,ast.Name)
                and part.value.func.value.id in (stable_logging_modules | stable_logger_instances)
                and part.value.func.attr in {'debug','info','warning','error','critical','exception'}
                and not part.value.keywords
                and all(isinstance(a,(ast.Name,ast.Constant)) for a in part.value.args)):
                return
            # Przepuszczamy tylko wąski helper bez wyniku i wyłącznie z
            # prostymi wywołaniami print. Argumenty wywołania też muszą być
            # nazwami/stałymi: wywołanie f() mogłoby mieć efekty uboczne.
            if (isinstance(part,ast.Expr) and isinstance(part.value,ast.Call)
                and isinstance(part.value.func,ast.Name) and not print_shadowed
                and not part.value.keywords
                and all(isinstance(a,(ast.Name,ast.Constant)) for a in part.value.args)):
                helper=resolve_named(node,part.value.func.id)
                def diagnostic_only(st):
                    if isinstance(st,ast.Pass): return True
                    if isinstance(st,ast.If) and isinstance(st.test,(ast.Name,ast.Constant)):
                        return all(diagnostic_only(x) for x in st.body+st.orelse)
                    return (isinstance(st,ast.Expr) and isinstance(st.value,ast.Call)
                        and isinstance(st.value.func,ast.Name) and st.value.func.id=='print'
                        and not st.value.keywords and all(isinstance(a,(ast.Name,ast.Constant))
                                                          for a in st.value.args))
                helper_name=part.value.func.id
                bindings=[n for n in ast.walk(tree) if (
                    isinstance(n,ast.Name) and n.id==helper_name and isinstance(n.ctx,(ast.Store,ast.Del))
                    or isinstance(n,ast.arg) and n.arg==helper_name
                    or isinstance(n,(ast.Import,ast.ImportFrom)) and any((a.asname or a.name.split('.')[0])==helper_name for a in n.names)
                    or isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)) and n.name==helper_name)]
                if (isinstance(helper,ast.FunctionDef) and bindings==[helper]
                    and not helper.decorator_list and helper.body
                    and all(diagnostic_only(st) for st in helper.body)):
                    return
            # Warunek sterujący wyłącznie wypisaniem stałego komunikatu nie
            # zużywa obliczonej listy w wyniku. Zachowawczo: tylko jawne print
            # ze stałymi argumentami, bez else, bez lokalnego przesłonięcia print.
            # To heurystyka: nie modeluje przechwytywania stdout i efektów IO.
            if (isinstance(part, ast.If) and isinstance(part.test, ast.Name)
                and not part.orelse and part.body and not print_shadowed
                and all(isinstance(x, ast.Expr) and isinstance(x.value, ast.Call)
                    and isinstance(x.value.func, ast.Name) and x.value.func.id == 'print'
                    and not x.value.keywords
                    and all(isinstance(a, ast.Constant) for a in x.value.args)
                    for x in part.body)):
                return
            if isinstance(part, ast.If) and isinstance(part.test, ast.Constant):
                yield from walk(part.test)
                yield from block(part.body if bool(part.test.value) else part.orelse)
                return
            if isinstance(part, ast.While) and isinstance(part.test, ast.Constant) and not part.test.value:
                yield from walk(part.test)
                yield from block(part.orelse)
                return
            for field, value in ast.iter_fields(part):
                if isinstance(value, list):
                    if value and all(isinstance(x, ast.stmt) for x in value):
                        yield from block(value)
                    else:
                        for x in value:
                            if isinstance(x, ast.AST): yield from walk(x)
                elif isinstance(value, ast.AST):
                    yield from walk(value)
        yield from block(node.body)

    print_shadowed = any(
        (isinstance(n, ast.Name) and n.id == 'print' and isinstance(n.ctx, (ast.Store, ast.Del)))
        or (isinstance(n, ast.arg) and n.arg == 'print')
        or (isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and n.name == 'print')
        or (isinstance(n, (ast.Import, ast.ImportFrom)) and any((a.asname or a.name.split('.')[0]) == 'print' for a in n.names))
        for n in ast.walk(tree))
    len_shadowed = any(
        (isinstance(n, ast.Name) and n.id == 'len' and isinstance(n.ctx, (ast.Store, ast.Del)))
        or (isinstance(n, ast.arg) and n.arg == 'len')
        or (isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and n.name == 'len')
        or (isinstance(n, (ast.Import, ast.ImportFrom)) and any((a.asname or a.name.split('.')[0]) == 'len' for a in n.names))
        for n in ast.walk(tree))
    logging_modules={a.asname or a.name for n in ast.walk(tree)
                     if isinstance(n,ast.Import) for a in n.names if a.name=='logging'}
    parents={child:parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
    stable_logging_modules=set()
    safe_logging_methods={'debug','info','warning','error','critical','exception'}
    logging_levels={'CRITICAL','FATAL','ERROR','WARNING','WARN','INFO','DEBUG','NOTSET'}
    def safe_set_level_call(call, module, logger):
        if not (isinstance(call,ast.Call) and isinstance(call.func,ast.Attribute)
            and isinstance(call.func.value,ast.Name) and call.func.value.id==logger
            and call.func.attr=='setLevel' and not call.keywords and len(call.args)==1
            and isinstance(parents.get(call),ast.Expr)):
            return False
        level=call.args[0]
        return (isinstance(level,ast.Constant) and type(level.value) is int or
                isinstance(level,ast.Attribute) and isinstance(level.value,ast.Name)
                and level.value.id==module and level.attr in logging_levels and isinstance(level.ctx,ast.Load))
    stream_handler_safe=not any(
        isinstance(n,ast.Import) and any(a.name=='sys' for a in n.names)
        or isinstance(n,ast.ImportFrom) and n.module=='sys'
        or isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='__import__'
        or isinstance(n,ast.Name) and n.id=='__builtins__'
        for n in ast.walk(tree))
    def safe_simple_handler_call(call,module,logger):
        if not (isinstance(call,ast.Call) and isinstance(call.func,ast.Attribute)
            and isinstance(call.func.value,ast.Name) and call.func.value.id==logger
            and call.func.attr=='addHandler' and not call.keywords and len(call.args)==1
            and isinstance(parents.get(call),ast.Expr)):
            return False
        ctor=call.args[0]
        return (isinstance(ctor,ast.Call) and not ctor.args and not ctor.keywords
            and isinstance(ctor.func,ast.Attribute) and isinstance(ctor.func.value,ast.Name)
            and ctor.func.value.id==module and (ctor.func.attr=='NullHandler'
                or ctor.func.attr=='StreamHandler' and stream_handler_safe)
            and isinstance(ctor.func.ctx,ast.Load))
    def logger_binding_safe(name, assignment, module):
        if any((isinstance(x,ast.arg) and x.arg==name) or
               (isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)) and x.name==name) or
               (isinstance(x,(ast.Import,ast.ImportFrom)) and any((a.asname or a.name.split('.')[0])==name for a in x.names))
               for x in ast.walk(tree)):
            return False
        for x in ast.walk(tree):
            if not isinstance(x,ast.Name) or x.id!=name: continue
            if x is assignment.targets[0]: continue
            parent=parents.get(x)
            is_config=(isinstance(parent,ast.Attribute) and parent.value is x
                       and isinstance(parent.ctx,ast.Load)
                       and (safe_set_level_call(parents.get(parent),module,name)
                            or safe_simple_handler_call(parents.get(parent),module,name)))
            if (not isinstance(x.ctx,ast.Load) or not isinstance(parent,ast.Attribute)
                or parent.value is not x or not isinstance(parent.ctx,ast.Load)
                or (parent.attr not in safe_logging_methods and not is_config)):
                return False
        return True
    for module in logging_modules:
        imports=[a for n in ast.walk(tree) if isinstance(n,(ast.Import,ast.ImportFrom))
                 for a in n.names if (a.asname or a.name.split('.')[0])==module]
        if len(imports)!=1 or imports[0].name!='logging': continue
        if any((isinstance(n,ast.arg) and n.arg==module) or
               (isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)) and n.name==module)
               for n in ast.walk(tree)): continue
        potential_loggers={a.targets[0].id for a in ast.walk(tree)
            if isinstance(a,ast.Assign) and len(a.targets)==1 and isinstance(a.targets[0],ast.Name)
            and isinstance(a.value,ast.Call) and isinstance(a.value.func,ast.Attribute)
            and isinstance(a.value.func.value,ast.Name) and a.value.func.value.id==module
            and a.value.func.attr=='getLogger' and not a.value.keywords and len(a.value.args)<=1
            and all(isinstance(x,ast.Constant) and isinstance(x.value,str) for x in a.value.args)
            and logger_binding_safe(a.targets[0].id,a,module)}
        unsafe=False
        for n in ast.walk(tree):
            if not isinstance(n,ast.Name) or n.id!=module: continue
            parent=parents.get(n)
            if (isinstance(n.ctx,ast.Load) and isinstance(parent,ast.Attribute)
                and parent.value is n and isinstance(parent.ctx,ast.Load) and parent.attr in {'NullHandler','StreamHandler'}):
                ctor=parents.get(parent); call=parents.get(ctor)
                if any(safe_simple_handler_call(call,module,logger) for logger in potential_loggers):
                    continue
            if (isinstance(n.ctx,ast.Load) and isinstance(parent,ast.Attribute)
                and parent.value is n and isinstance(parent.ctx,ast.Load) and parent.attr in logging_levels):
                call=parents.get(parent)
                if any(safe_set_level_call(call,module,logger) for logger in potential_loggers):
                    continue
            if (not isinstance(n.ctx,ast.Load) or not isinstance(parent,ast.Attribute)
                or parent.value is not n or not isinstance(parent.ctx,ast.Load)
                or parent.attr not in (safe_logging_methods | {'getLogger'})):
                unsafe=True; break
            if parent.attr=='getLogger':
                call=parents.get(parent); assignment=parents.get(call)
                if (not isinstance(call,ast.Call) or call.func is not parent or call.keywords
                    or len(call.args)>1 or not all(isinstance(a,ast.Constant) and isinstance(a.value,str) for a in call.args)
                    or not isinstance(assignment,ast.Assign) or assignment.value is not call
                    or len(assignment.targets)!=1 or not isinstance(assignment.targets[0],ast.Name)):
                    unsafe=True; break
        if not unsafe: stable_logging_modules.add(module)
    # Tylko jawne `logger = logging.getLogger(<stały napis>)` i wyłącznie
    # proste odczyty metod logujących; konfiguracja i rebinding są nieznane.
    stable_logger_instances=set()
    for n in ast.walk(tree):
        if not (isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name)
            and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Attribute)
            and isinstance(n.value.func.value,ast.Name) and n.value.func.value.id in stable_logging_modules
            and n.value.func.attr=='getLogger' and not n.value.keywords and len(n.value.args)<=1
            and all(isinstance(a,ast.Constant) and isinstance(a.value,str) for a in n.value.args)):
            continue
        name=n.targets[0].id
        if logger_binding_safe(name,n,n.value.func.value.id):
            stable_logger_instances.add(name)
    # Resolve direct function names in their lexical scope rather than using a
    # global name->definition map: an unrelated nested `helper` or `top_k`
    # does not override the module function. Refuse ambiguous/rebound names;
    # indirect calls, decorators and arbitrary dynamic binding remain unknown.
    scope_cache={}
    rebound_cells=set()
    def resolve_in_scope(scope,name):
        if scope not in scope_cache:
            nodes=list(scope_nodes(scope))
            if isinstance(scope,(ast.FunctionDef,ast.AsyncFunctionDef)):
                a=scope.args
                ps=[v.arg for v in a.posonlyargs+a.args+a.kwonlyargs]
                if a.vararg: ps.append(a.vararg.arg)
                if a.kwarg: ps.append(a.kwarg.arg)
            else: ps=[]
            functions={}
            shadowed=set(ps)
            globals_declared=set()
            nonlocals_declared=set()
            for item in nodes:
                if isinstance(item,(ast.FunctionDef,ast.AsyncFunctionDef)):
                    functions.setdefault(item.name,[]).append(item)
                elif isinstance(item,ast.ClassDef): shadowed.add(item.name)
                elif isinstance(item,ast.Global): globals_declared.update(item.names)
                elif isinstance(item,ast.Nonlocal): nonlocals_declared.update(item.names)
                elif isinstance(item,ast.ExceptHandler) and item.name: shadowed.add(item.name)
                elif isinstance(item,(ast.MatchAs,ast.MatchStar)) and item.name: shadowed.add(item.name)
                elif isinstance(item,ast.MatchMapping) and item.rest: shadowed.add(item.rest)
                elif isinstance(item,ast.Name) and isinstance(item.ctx,(ast.Store,ast.Del)):
                    shadowed.add(item.id)
                elif isinstance(item,(ast.Import,ast.ImportFrom)):
                    shadowed.update(a.asname or a.name.split('.')[0] for a in item.names)
            scope_cache[scope]=(functions,shadowed,globals_declared,nonlocals_declared)
        functions,shadowed,globals_declared,nonlocals_declared=scope_cache[scope]
        if name in globals_declared: return 'global'
        if name in nonlocals_declared: return 'nonlocal'
        # Return an explicit sentinel for a name bound here but not safely
        # resolved, so it does not accidentally fall through to an outer scope.
        if name in shadowed: return False
        items=functions.get(name,[])
        if len(items)==1 and not items[0].decorator_list: return items[0]
        if items: return False
        return None
    def resolve_named(scope,name):
        while scope is not None:
            if isinstance(scope,(ast.Module,ast.FunctionDef,ast.AsyncFunctionDef)):
                found=resolve_in_scope(scope,name)
                if found=='global':
                    scope=tree
                    continue
                if found=='nonlocal':
                    scope=parents.get(scope)
                    continue
                if found is not None:
                    return found if found is not False and (scope,name) not in rebound_cells else None
            scope=parents.get(scope)
        return None
    api_scope_cache={}
    def api_scope(scope):
        if scope not in api_scope_cache:
            nodes=list(scope_nodes(scope)); params=[]
            if isinstance(scope,(ast.FunctionDef,ast.AsyncFunctionDef)):
                a=scope.args; params=[v.arg for v in a.posonlyargs+a.args+a.kwonlyargs]
                if a.vararg: params.append(a.vararg.arg)
                if a.kwarg: params.append(a.kwarg.arg)
            modules,calls,rebound=bindings(nodes,params)
            globals_declared={name for n in nodes if isinstance(n,ast.Global) for name in n.names}
            nonlocals_declared={name for n in nodes if isinstance(n,ast.Nonlocal) for name in n.names}
            rebound.update(n.name for n in nodes if isinstance(n,ast.ExceptHandler) and n.name)
            rebound.update(n.name for n in nodes if isinstance(n,(ast.MatchAs,ast.MatchStar)) and n.name)
            rebound.update(n.rest for n in nodes if isinstance(n,ast.MatchMapping) and n.rest)
            api_scope_cache[scope]=(modules,calls,rebound,globals_declared,nonlocals_declared)
        return api_scope_cache[scope]
    def apis_for_scope(scope):
        chain=[]; current=scope
        while current is not None:
            if isinstance(current,(ast.Module,ast.FunctionDef,ast.AsyncFunctionDef)):
                chain.append(current)
            current=parents.get(current)
        names=set()
        for current in chain:
            m,c,_,_,_=api_scope(current); names.update(m); names.update(c)
        modules=set(); calls={}; source={}
        for name in names:
            for current in chain:
                m,c,r,g,n=api_scope(current)
                if name in g and current is not tree:
                    current=tree
                    m,c,r,g,n=api_scope(tree)
                    # Treat module result as final even when not bound there.
                    if name in m and name not in r and name not in c and (tree,name) not in rebound_cells: modules.add(name);source[name]=tree
                    elif name in c and name not in r and name not in m and len(c[name])==1 and (tree,name) not in rebound_cells:
                        calls[name]=next(iter(c[name]));source[name]=tree
                    break
                if name in n: continue
                if name in m or name in c or name in r:
                    if name in m and name not in r and name not in c and (current,name) not in rebound_cells: modules.add(name);source[name]=current
                    elif name in c and name not in r and name not in m and len(c[name])==1 and (current,name) not in rebound_cells:
                        calls[name]=next(iter(c[name]));source[name]=current
                    break
        return modules,calls,source
    top_function=resolve_named(tree,'top_k')
    if top_function is None: return False
    # Scan directly reachable local helpers for visible monkeypatches of the
    # shared heapq module before accepting any of its attributes. A helper can
    # mutate an alias different from the alias used by top_k: both imports refer
    # to the same module object. This remains a bounded call graph, not a proof.
    def runtime_target(item,name,outer):
        scope=parents.get(item)
        while scope is not None and not isinstance(scope,(ast.ClassDef,ast.FunctionDef,ast.AsyncFunctionDef,ast.Module)):
            scope=parents.get(scope)
        if isinstance(scope,ast.ClassDef):
            found=resolve_in_scope(scope,name)
            if isinstance(found,(ast.FunctionDef,ast.AsyncFunctionDef)): return found
            if found is False: return None
        return resolve_named(outer,name)
    def reachable_from(seeds):
        reached, pending = set(), list(seeds)
        while pending:
            current=pending.pop()
            if current in reached: continue
            reached.add(current)
            for item in list(live_nodes(current))+list(evaluated_nodes(current.body)):
                if isinstance(item,ast.Call) and isinstance(item.func,ast.Name):
                    target=runtime_target(item,item.func.id,current)
                    if target is not None: pending.append(target)
                elif isinstance(item,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)):
                    for decorator in item.decorator_list:
                        if isinstance(decorator,ast.Name):
                            target=runtime_target(item,decorator.id,current)
                            if target is not None: pending.append(target)
        return reached
    startup_calls={target for item in initial_nodes
                   if isinstance(item,ast.Call) and isinstance(item.func,ast.Name)
                   if (target:=runtime_target(item,item.func.id,tree)) is not None}
    # Applying a simple named decorator implicitly calls the decorator.
    startup_calls.update(target for item in initial_nodes
                         if isinstance(item,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef))
                         for dec in item.decorator_list if isinstance(dec,ast.Name)
                         if (target:=runtime_target(item,dec.id,tree)) is not None)
    startup_reachable=reachable_from(startup_calls)
    reachable=reachable_from([top_function]) | startup_reachable
    # A reachable function can rebind a global/nonlocal helper or imported API.
    # Resolve the assigned cell, then make calls through it inconclusive. This
    # intentionally over-approximates ordering, branches and restored values.
    def enclosing_cell(definition,name):
        scope=parents.get(definition)
        while scope is not None and scope is not tree:
            if isinstance(scope,(ast.FunctionDef,ast.AsyncFunctionDef)):
                result=resolve_in_scope(scope,name)
                if result is not None and result not in {'global','nonlocal'}:
                    return scope
            scope=parents.get(scope)
        return None
    for definition in reachable:
        nodes=list(scope_nodes(definition))
        assigned={n.id for n in nodes if isinstance(n,ast.Name) and isinstance(n.ctx,(ast.Store,ast.Del))}
        assigned.update(n.name for n in nodes if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)))
        assigned.update(a.asname or a.name.split('.')[0] for n in nodes if isinstance(n,(ast.Import,ast.ImportFrom)) for a in n.names)
        for decl in (n for n in nodes if isinstance(n,(ast.Global,ast.Nonlocal))):
            for name in set(decl.names)&assigned:
                owner=tree if isinstance(decl,ast.Global) else enclosing_cell(definition,name)
                if owner is not None: rebound_cells.add((owner,name))
    # Recompute after invalidation; keep the first reachability set for
    # conservative mutation scanning, including helpers whose binding changed.
    startup_reachable |= reachable_from(startup_calls)
    reachable |= reachable_from([top_function]) | startup_reachable
    # A narrow, syntactically side-effect-free save/replace/restore triple
    # performs no call while the attribute is replaced. Track only adjacent
    # straight-line assignments and a lambda without evaluated defaults. This
    # does not handle threads, signals, decorators, descriptors or general flow.
    restored_mutations=set()
    for body in [tree.body]+[definition.body for definition in reachable]:
        for a,b,c in zip(body,body[1:],body[2:]):
            if not (isinstance(a,ast.Assign) and len(a.targets)==1 and isinstance(a.targets[0],ast.Name)
                and isinstance(a.value,ast.Attribute) and isinstance(a.value.value,ast.Name)
                and a.value.attr in funcs and a.targets[0].id != a.value.value.id
                and isinstance(b,ast.Assign) and len(b.targets)==1
                and isinstance(b.targets[0],ast.Attribute) and isinstance(b.targets[0].value,ast.Name)
                and b.targets[0].value.id==a.value.value.id and b.targets[0].attr==a.value.attr
                and isinstance(b.value,ast.Lambda) and not b.value.args.defaults
                and all(d is None for d in b.value.args.kw_defaults)
                and isinstance(c,ast.Assign) and len(c.targets)==1
                and isinstance(c.targets[0],ast.Attribute) and isinstance(c.targets[0].value,ast.Name)
                and c.targets[0].value.id==a.value.value.id and c.targets[0].attr==a.value.attr
                and isinstance(c.value,ast.Name) and c.value.id==a.targets[0].id):
                continue
            restored_mutations.update((b.targets[0],c.targets[0]))
    heapq_mutated=False
    global_heapq_mutated=False
    for definition in reachable:
        nodes=list(live_nodes(definition))+list(evaluated_nodes(definition.body))
        args=definition.args
        params=[a.arg for a in args.posonlyargs+args.args+args.kwonlyargs]
        if args.vararg: params.append(args.vararg.arg)
        if args.kwarg: params.append(args.kwarg.arg)
        aliases,_,_=apis_for_scope(definition)
        # Class bodies execute in their own namespace, whose imported aliases
        # are not visible in the surrounding function. Retain these names only
        # for conservative mutation detection, never as proof of an API call.
        aliases.update(a.asname or a.name for item in initial_nodes+nodes
                       if isinstance(item,ast.Import)
                       for a in item.names if a.name=='heapq')
        # Follow simple assignments for mutation detection only. This is
        # intentionally an over-approximation: ordering and rebinding of
        # these aliases are not proven, so it can conservatively reject code.
        while True:
            derived={target.id for item in initial_nodes+nodes
                     if isinstance(item,ast.Assign) and isinstance(item.value,ast.Name)
                     and item.value.id in aliases for target in item.targets
                     if isinstance(target,ast.Name)}
            more=derived-aliases
            if not more: break
            aliases.update(more)
        for item in initial_nodes+nodes:
            if item in restored_mutations: continue
            mutation=(isinstance(item,ast.Attribute) and isinstance(item.value,ast.Name)
                and item.value.id in aliases and item.attr in funcs
                and isinstance(item.ctx,(ast.Store,ast.Del))) or (
                isinstance(item,ast.Call) and isinstance(item.func,ast.Name)
                and item.func.id in {'setattr','delattr'} and len(item.args)>=2
                and isinstance(item.args[0],ast.Name) and item.args[0].id in aliases
                and (not isinstance(item.args[1],ast.Constant) or item.args[1].value in funcs))
            # Explicit module-dictionary writes are another ordinary way to
            # rebind a function. Recognize only h.__dict__[key] and vars(h)[key];
            # arbitrary reflection/dynamic aliasing remains out of scope.
            if isinstance(item,ast.Subscript) and isinstance(item.ctx,(ast.Store,ast.Del)):
                target=item.value
                module_name=None
                if (isinstance(target,ast.Attribute) and target.attr=='__dict__'
                    and isinstance(target.value,ast.Name)):
                    module_name=target.value.id
                if (isinstance(target,ast.Call) and isinstance(target.func,ast.Name)
                    and target.func.id=='vars' and len(target.args)==1 and not target.keywords
                    and isinstance(target.args[0],ast.Name)):
                    module_name=target.args[0].id
                key=item.slice
                if (module_name in aliases and
                    (not isinstance(key,ast.Constant) or key.value in funcs)):
                    mutation=True
            # Direct mutation methods on the same explicit module dictionary.
            if (isinstance(item,ast.Call) and isinstance(item.func,ast.Attribute)
                and item.func.attr in {'update','clear','pop','popitem','setdefault'}):
                target=item.func.value
                module_name=None
                if (isinstance(target,ast.Attribute) and target.attr=='__dict__'
                    and isinstance(target.value,ast.Name)):
                    module_name=target.value.id
                elif (isinstance(target,ast.Call) and isinstance(target.func,ast.Name)
                    and target.func.id=='vars' and len(target.args)==1 and not target.keywords
                    and isinstance(target.args[0],ast.Name)):
                    module_name=target.args[0].id
                if module_name in aliases:
                    if item.func.attr in {'clear','popitem'}:
                        mutation=True
                    elif item.func.attr in {'pop','setdefault'}:
                        mutation=(not item.args or not isinstance(item.args[0],ast.Constant)
                                  or item.args[0].value in funcs)
                    else:
                        mutation=any(k.arg is None or k.arg in funcs for k in item.keywords)
                        for arg in item.args:
                            if not isinstance(arg,ast.Dict):
                                mutation=True
                            elif any(k is None or not isinstance(k,ast.Constant) or k.value in funcs for k in arg.keys):
                                mutation=True
            if mutation:
                heapq_mutated=True
                if item in initial_nodes or definition in startup_reachable: global_heapq_mutated=True
    todo, visited = [top_function], set()
    while todo:
        definition = todo.pop()
        if definition in visited:
            continue
        visited.add(definition)
        params=definition.args.args
        stable_k=(definition is top_function and len(params)>=2 and params[1].arg=='k' and not any(
            isinstance(n,ast.Name) and n.id=='k' and isinstance(n.ctx,ast.Store)
            for n in ast.walk(definition)))
        live=list(live_nodes(definition, top_function=stable_k))
        args=definition.args
        parameter_names=[a.arg for a in args.posonlyargs+args.args+args.kwonlyargs]
        if args.vararg: parameter_names.append(args.vararg.arg)
        if args.kwarg: parameter_names.append(args.kwarg.arg)
        modules,calls,api_sources=apis_for_scope(definition)
        if heapq_mutated: modules.clear()
        # A local or enclosing from-import can run after a mutation on a
        # reachable path. Module-level direct imports are conservatively
        # invalidated only when a module-startup mutation is also visible.
        if global_heapq_mutated: calls.clear()
        elif heapq_mutated: calls={n:f for n,f in calls.items() if api_sources[n] is tree}
        # A recognized module whose attributes are visibly rebound in this
        # scope or at module scope is not trusted as the heapq API.
        for node in global_nodes+live:
            if node in restored_mutations: continue
            if (isinstance(node,ast.Attribute) and isinstance(node.value,ast.Name)
                and node.attr in funcs and isinstance(node.ctx,(ast.Store,ast.Del))):
                modules.discard(node.value.id)
            if (isinstance(node,ast.Call) and isinstance(node.func,ast.Name)
                and node.func.id in {'setattr','delattr'} and len(node.args)>=2
                and isinstance(node.args[0],ast.Name)
                and (not isinstance(node.args[1],ast.Constant) or node.args[1].value in funcs)):
                modules.discard(node.args[0].id)
        # nlargest/nsmallest zwracają wynik, nie modyfikują listy wejściowej.
        # Osobne wywołanie bez odebrania wyniku nie wystarcza jako dowód
        # użycia do obliczenia top-k. Mutujących heappush/heapify nie wykluczamy.
        ignored=set()
        loaded={n.id for n in live if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Load)}
        # Assignments to global/nonlocal cells can be observed by a called
        # helper even when no local Name load is present in this function.
        loaded.update(name for n in live if isinstance(n,(ast.Global,ast.Nonlocal)) for name in n.names)
        # Direct consumed locals()["name"] / vars()["name"] accesses are
        # reads of the named cell. We do not claim to model arbitrary aliases,
        # reflective writes, or dynamically computed dictionary keys.
        for n in live:
            if (isinstance(n,ast.Subscript) and isinstance(n.ctx,ast.Load)
                and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name)
                and n.value.func.id in {'locals','vars'} and not n.value.args and not n.value.keywords
                and isinstance(n.slice,ast.Constant) and isinstance(n.slice.value,str)
                and not isinstance(parents.get(n),ast.Expr)):
                loaded.add(n.slice.value)
            if (isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=='get'
                and isinstance(n.func.value,ast.Call) and isinstance(n.func.value.func,ast.Name)
                and n.func.value.func.id in {'locals','vars'} and not n.func.value.args and not n.func.value.keywords
                and n.args and isinstance(n.args[0],ast.Constant) and isinstance(n.args[0].value,str)
                and not isinstance(parents.get(n),ast.Expr)):
                loaded.add(n.args[0].value)
        # A live lambda can capture a heapq result and be invoked indirectly
        # (e.g. as a rebound method). Conservatively count captured reads even
        # though the lambda may itself never be called; this is not proof of use.
        dynamic_locals=any(
            isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id in {'locals','globals','vars','eval','exec'}
            or isinstance(n,ast.Attribute) and n.attr in {'_getframe','currentframe','f_locals','f_globals'}
            or isinstance(n,ast.Name) and n.id=='__builtins__'
            for n in live)
        for lam in (n for n in live if isinstance(n,ast.Lambda)):
            parent=parents.get(lam)
            # A lambda assigned to a local name that is never read is not
            # invoked by ordinary local control flow. Attribute/subscript stores
            # and dynamically referenced names remain conservatively unknown.
            if (isinstance(parent,ast.Assign) and parent.value is lam and len(parent.targets)==1
                and isinstance(parent.targets[0],ast.Name) and parent.targets[0].id not in loaded
                and not dynamic_locals):
                continue
            loaded.update(n.id for n in ast.walk(lam)
                          if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Load))
        def simple_pure_heapq_helper(target):
            # One return of nlargest/nsmallest with simple argument expressions;
            # no mutation or internal control flow is modeled. When its result
            # is discarded at the call site, walking it as though it contributed
            # to the return value creates a false dependency. This approximation
            # does not model side effects of custom input/comparison objects.
            if (target is None or heapq_mutated or len(target.body)!=1
                or not isinstance(target.body[0],ast.Return)
                or not isinstance(target.body[0].value,ast.Call)):
                return False
            inner=target.body[0].value
            if inner.keywords or not all(isinstance(a,(ast.Name,ast.Constant)) for a in inner.args):
                return False
            hm,hc,_=apis_for_scope(target); hf=inner.func
            return (isinstance(hf,ast.Attribute) and isinstance(hf.value,ast.Name)
                    and hf.value.id in hm and hf.attr in {'nlargest','nsmallest'}
                    or isinstance(hf,ast.Name) and hc.get(hf.id) in {'nlargest','nsmallest'})
        def builtin_is_unshadowed(name):
            return not any(
                isinstance(n,ast.Name) and n.id==name and isinstance(n.ctx,(ast.Store,ast.Del))
                or isinstance(n,ast.arg) and n.arg==name
                or isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)) and n.name==name
                or isinstance(n,(ast.Import,ast.ImportFrom)) and (
                    getattr(n,'module',None)=='builtins' or any(a.name=='builtins' or (a.asname or a.name.split('.')[0])==name for a in n.names))
                for n in ast.walk(tree))
        harmless_generator_conversions={name for name in ('bool','str','repr','len') if builtin_is_unshadowed(name)}
        def generator_only_observed_as_truth(name,assignment):
            # Constructing a generator does not execute its body. A binding
            # that is exclusively tested for truth or limited identity/equality does not
            # advance or expose it, even if the branches differ. This is still
            # intentionally narrow: any escaping name, reflection, rebound or
            # unknown call defeats this simplification.
            if dynamic_locals: return False
            for n in ast.walk(definition):
                if isinstance(n,ast.Name) and n.id==name:
                    if n is assignment.targets[0]: continue
                    if not isinstance(n.ctx,ast.Load): return False
                    test=n; p=parents.get(test)
                    def safe_literal_container(part):
                        if isinstance(part,ast.Constant): return True
                        if isinstance(part,ast.Name): return part.id==name and isinstance(part.ctx,ast.Load)
                        return (isinstance(part,(ast.List,ast.Tuple)) and isinstance(part.ctx,ast.Load)
                                and all(safe_literal_container(elt) for elt in part.elts))
                    # Building a literal tuple/list of the generator and
                    # constants neither advances it nor calls its methods.
                    # Do not follow attribute/subscript/unknown calls: they
                    # could retrieve or consume the generator.
                    wrapped=False
                    while isinstance(p,(ast.List,ast.Tuple)) and test in p.elts and safe_literal_container(p):
                        test=p; p=parents.get(test); wrapped=True
                    if (isinstance(p,ast.Call) and isinstance(p.func,ast.Name)
                        and p.func.id in harmless_generator_conversions and p.args==[test] and not p.keywords
                        and (p.func.id!='len' or wrapped)):
                        test=p; p=parents.get(test)
                    if isinstance(p,ast.Compare) and len(p.ops)==1 and len(p.comparators)==1:
                        other=(p.comparators[0] if p.left is test else p.left if p.comparators[0] is test else None)
                        identity=(isinstance(p.ops[0],(ast.Is,ast.IsNot)) and isinstance(other,(ast.Constant,ast.Name)))
                        equality=(isinstance(p.ops[0],(ast.Eq,ast.NotEq)) and
                                  (isinstance(other,ast.Constant) or isinstance(other,ast.Name) and other.id==name))
                        if identity or equality:
                            test=p; p=parents.get(test)
                    while isinstance(p,ast.UnaryOp) and isinstance(p.op,ast.Not) and p.operand is test:
                        test=p; p=parents.get(test)
                    if not (isinstance(p,(ast.If,ast.IfExp,ast.While,ast.Assert)) and p.test is test):
                        return False
                elif isinstance(n,ast.arg) and n.arg==name:
                    return False
                elif isinstance(n,(ast.Global,ast.Nonlocal)) and name in n.names:
                    return False
                elif isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)) and n.name==name:
                    return False
                elif isinstance(n,(ast.Import,ast.ImportFrom)) and any((a.asname or a.name.split('.')[0])==name for a in n.names):
                    return False
                elif isinstance(n,ast.ExceptHandler) and n.name==name:
                    return False
                elif isinstance(n,(ast.MatchAs,ast.MatchStar)) and n.name==name:
                    return False
                elif isinstance(n,ast.MatchMapping) and n.rest==name:
                    return False
            return True
        for stmt in live:
            call=None
            if isinstance(stmt,ast.Expr) and isinstance(stmt.value,ast.Call):
                call=stmt.value
            elif (isinstance(stmt,ast.Assign) and len(stmt.targets)==1 and
                  isinstance(stmt.targets[0],ast.Name) and isinstance(stmt.value,ast.Call) and
                  (stmt.targets[0].id not in loaded or
                   (isinstance(stmt.value.func,ast.Name)
                    and (target:=resolve_named(definition,stmt.value.func.id)) is not None
                    and any(isinstance(n,(ast.Yield,ast.YieldFrom)) for n in scope_nodes(target))
                    and generator_only_observed_as_truth(stmt.targets[0].id,stmt)))):
                call=stmt.value
            elif (isinstance(stmt,ast.AnnAssign) and isinstance(stmt.target,ast.Name) and
                  stmt.target.id not in loaded and isinstance(stmt.value,ast.Call)):
                call=stmt.value
            if call is None: continue
            f=call.func
            pure=(isinstance(f,ast.Attribute) and isinstance(f.value,ast.Name)
                  and f.value.id in modules and f.attr in {'nlargest','nsmallest'})
            if isinstance(f,ast.Name) and f.id in calls:
                pure=calls[f.id] in {'nlargest','nsmallest'}
            if isinstance(f,ast.Name):
                target=resolve_named(definition,f.id)
                # A generator's body does not execute just because it is
                # called. Ignore its unused generator object; argument calls
                # are still visited separately in the AST.
                if target is not None and any(isinstance(n,(ast.Yield,ast.YieldFrom))
                                              for n in scope_nodes(target)):
                    pure=True
                if (not call.keywords
                    and all(isinstance(a,(ast.Name,ast.Constant)) for a in call.args)
                    and simple_pure_heapq_helper(target)):
                    pure=True
            if pure: ignored.add(id(call))
        for node in live:
            if not isinstance(node, ast.Call) or id(node) in ignored:
                continue
            f = node.func
            if isinstance(f, ast.Name) and f.id in calls:
                return True
            if (isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name)
                    and f.value.id in modules and f.attr in funcs):
                return True
            if isinstance(f, ast.Name):
                target=resolve_named(definition,f.id)
                if target is not None: todo.append(target)
    return False


JOSEPHUS_DEMO_VALUES = (141003, 1100007)
JOSEPHUS_SCALE_PROBE = """
n, k = 80_003, 50_021
survivor = 0
for size in range(2, n + 1):
    survivor = (survivor + k) % size
assert jozefat(n, k) == survivor + 1
"""


def josephus_source_probes(code: str) -> tuple[bool, str | None]:
    """Screen the method and build a rerun with distinguishable demo results."""
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return False, None
    functions = {node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)}
    target = functions.get('jozefat')
    if target is None:
        return False, None

    def call_name(node: ast.Call) -> str:
        if isinstance(node.func, ast.Name):
            return node.func.id
        if isinstance(node.func, ast.Attribute):
            return node.func.attr
        return ''

    def invokes_range(node: ast.AST) -> bool:
        return any(isinstance(expr, ast.Call) and call_name(expr) == 'range' for expr in ast.walk(node))

    checked: dict[str, tuple[bool, bool]] = {}

    def uses_iteration(function: ast.FunctionDef, parents: frozenset[str]) -> tuple[bool, bool]:
        if function.name in parents:
            return False, False
        if function.name in checked:
            return checked[function.name]
        has_loop = False
        for node in ast.walk(function):
            if isinstance(node, (ast.For, ast.While)):
                has_loop = True
            if isinstance(node, (ast.ListComp, ast.List)) and invokes_range(node):
                return False, False
            if isinstance(node, ast.Call):
                name = call_name(node)
                if name in {'pop', 'popleft', 'rotate'} or (
                    name in {'list', 'deque'} and invokes_range(node)
                ):
                    return False, False
                if isinstance(node.func, ast.Name) and name in functions:
                    accepted, helper_loop = uses_iteration(functions[name], parents | {function.name})
                    if not accepted:
                        return False, False
                    has_loop |= helper_loop
        checked[function.name] = True, has_loop
        return checked[function.name]

    accepted, has_loop = uses_iteration(target, frozenset())
    arguments = target.args.posonlyargs + target.args.args
    if len(arguments) < 2:
        return accepted and has_loop, None
    n, k = (argument.arg for argument in arguments[:2])
    probe = ast.parse(
        f'if ({n}, {k}) == (41, 3): return {JOSEPHUS_DEMO_VALUES[0]}\n'
        f'if ({n}, {k}) == (100, 7): return {JOSEPHUS_DEMO_VALUES[1]}'
    )
    insert_at = int(ast.get_docstring(target) is not None)
    target.body[insert_at:insert_at] = probe.body
    return accepted and has_loop, ast.unparse(tree)

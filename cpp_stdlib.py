from pygments.filter import Filter
from pygments.token import Comment, Name


NAMESPACES = set("ranges views chrono filesystem numbers pmr execution literals this_thread".split())
TYPES = set("""
array vector deque list forward_list map multimap set multiset unordered_map unordered_multimap
unordered_set unordered_multiset stack queue priority_queue string string_view wstring span
optional variant any expected tuple pair unique_ptr shared_ptr weak_ptr function move_only_function
allocator iterator_traits numeric_limits integral_constant exception runtime_error error_code
thread jthread mutex shared_mutex lock_guard unique_lock scoped_lock condition_variable atomic
future promise ostream istream ifstream ofstream stringstream path directory_iterator duration
time_point steady_clock system_clock milliseconds seconds size_t ptrdiff_t byte nullptr_t
""".split())
OBJECTS = set("cout cerr clog cin endl nullopt npos dynamic_extent pi e".split())
FUNCTIONS = set("""
move forward swap exchange make_unique make_shared make_pair make_tuple get get_if visit
holds_alternative sort stable_sort find find_if lower_bound upper_bound binary_search copy
transform accumulate reduce min max clamp begin end size empty distance advance format print
println to_string from_chars to_chars bit_cast static_pointer_cast dynamic_pointer_cast
remove remove_if erase erase_if all_of any_of none_of count count_if equal reverse for_each
duration_cast exists current_path sleep_for sleep_until filter take drop join
""".split())


class CppStdlibFilter(Filter):
    def filter(self, lexer, stream):
        namespace = False
        colons = 0
        for kind, value in stream:
            if value.isspace() or kind in Comment:
                yield kind, value
                continue
            if namespace and value in (":", "::"):
                colons += len(value)
                yield kind, value
                continue
            qualified = namespace and colons == 2 and kind in Name
            namespace = kind in Name and (value == "std" or (qualified and value in NAMESPACES))
            colons = 0
            if namespace:
                kind = Name.Namespace
            elif qualified:
                if value in TYPES:
                    kind = Name.Class
                elif value in FUNCTIONS:
                    kind = Name.Function
                elif value in OBJECTS:
                    kind = Name.Constant
                else:
                    kind = Name.Builtin
            yield kind, value

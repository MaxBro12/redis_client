from typing import Mapping, Sequence


type JsonPrimitive = str | int | float | bool | None
type JsonValue = Mapping[str, JsonValue] | Sequence[JsonValue] | JsonPrimitive

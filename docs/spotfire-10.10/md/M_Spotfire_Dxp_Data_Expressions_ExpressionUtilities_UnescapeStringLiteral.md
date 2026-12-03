# ExpressionUtilitiesUnescapeStringLiteral Method

| ExpressionUtilitiesUnescapeStringLiteral Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Unescape a string literal, removes the starting and

            ending "/'-characters handles escape sequences and replaces all

            ""/''-string with a single "/'-character.
Escape Sequences: \uHHHH - Any Unicode character expressed as four hexadecimal digits. \ooo - A character in the range 0-255 expressed as three octal digits 0-7. \b - \u0008: backspace (BS) \t - \u0009: horizontal tab (HT) \n - \u000a: line feed (LF) \f - \u000c: form feed (FF) \r - \u000d: carriage return (CR) \\ - \u005c: backslash \
Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static string UnescapeStringLiteral( string literal )
```

##### Parameters
literalType:SystemStringThe escaped string literal.
##### Return Value
Type:StringThe unescaped string literal.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the literal does not start and end with either ' or " characters. |

## Examples

---
UnescapeStringLiteral("\"a\"\"b\"") gives the result "a\"b"

            UnescapeStringLiteral("'a''b'") gives the result "a'b"

            UnescapeStringLiteral("'a\"\"b'") gives the result "a\"\"b"
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ExpressionUtilities Class](T_Spotfire_Dxp_Data_Expressions_ExpressionUtilities.md)[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)
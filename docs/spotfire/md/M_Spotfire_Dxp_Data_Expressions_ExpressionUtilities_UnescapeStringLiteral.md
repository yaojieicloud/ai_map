# ExpressionUtilitiesUnescapeStringLiteral Method

| ExpressionUtilitiesUnescapeStringLiteral Method | Spotfire 15.1 API Reference |
| --- | --- |
Unescape a string literal, removes the starting and

            ending "/'-characters handles escape sequences and replaces all

            ""/''-string with a single "/'-character.
Escape Sequences:\ \uHHHH - Any Unicode character expressed as four hexadecimal digits.\ \ooo - A character in the range 0-255 expressed as three octal\ digits 0-7.\ \b - \u0008: backspace (BS)\ \t - \u0009: horizontal tab (HT)\ \n - \u000a: line feed (LF)\ \f - \u000c: form feed (FF)\ \r - \u000d: carriage return (CR)\ \\ - \u005c: backslash \
Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
UnescapeStringLiteral("\"a\"\"b\"") gives the result "a\"b"\

            UnescapeStringLiteral("'a''b'") gives the result "a'b"\

            UnescapeStringLiteral("'a\"\"b'") gives the result "a\"\"b"
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ExpressionUtilities Class](T_Spotfire_Dxp_Data_Expressions_ExpressionUtilities.md)[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)
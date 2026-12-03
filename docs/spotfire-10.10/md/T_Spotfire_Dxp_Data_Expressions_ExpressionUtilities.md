# ExpressionUtilities Class

| ExpressionUtilities Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Utilities for escaping and unescaping sting literals and names to be used in expressions.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.ExpressionsExpressionUtilitiesNamespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static class ExpressionUtilities
```

The ExpressionUtilities type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [EscapeIdentifier](M_Spotfire_Dxp_Data_Expressions_ExpressionUtilities_EscapeIdentifier.md) | Escapes an identifier (a column/hierarchy/view name) to be able to use special characters. Replaces all ']' characters with ']]' and adds '[' to the beginning and ']' to the end of the string. |
|   | [EscapeStringLiteral](M_Spotfire_Dxp_Data_Expressions_ExpressionUtilities_EscapeStringLiteral.md) | Escape string literal to be able to use special characters, adds escape sequences and " characters to the string. All "-characters are replace with "" and "-characters are added to the start and end of the string. |
|   | [UnescapeIdentifier](M_Spotfire_Dxp_Data_Expressions_ExpressionUtilities_UnescapeIdentifier.md) | Unescape an identifier (a column/hierarchy/view name). Removes the '[' and ']' characters at the beginning and end of the string and replaces all occurrences of ']]' with a single ']' character. |
|   | [UnescapeStringLiteral](M_Spotfire_Dxp_Data_Expressions_ExpressionUtilities_UnescapeStringLiteral.md) | Unescape a string literal, removes the starting and ending "/'-characters handles escape sequences and replaces all ""/''-string with a single "/'-character. Escape Sequences: \uHHHH - Any Unicode character expressed as four hexadecimal digits. \ooo - A character in the range 0-255 expressed as three octal digits 0-7. \b - \u0008: backspace (BS) \t - \u0009: horizontal tab (HT) \n - \u000a: line feed (LF) \f - \u000c: form feed (FF) \r - \u000d: carriage return (CR) \\ - \u005c: backslash \ |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)
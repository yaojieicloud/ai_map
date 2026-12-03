# ExpressionUtilitiesEscapeStringLiteral Method

| ExpressionUtilitiesEscapeStringLiteral Method | Spotfire 15.1 API Reference |
| --- | --- |
Escape string literal to be able to use special characters,

            adds escape sequences and " characters to the string.
All "-characters are replace with "" and "-characters are added to the start and end of the string.
Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static string EscapeStringLiteral( string literal )
```

##### Parameters
literalType:SystemStringThe unescaped string literal.
##### Return Value
Type:StringThe escaped string literal.
## Examples

---
EscapeStringLiteral("a\"b") gives the result "\"a\"\"b\""
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ExpressionUtilities Class](T_Spotfire_Dxp_Data_Expressions_ExpressionUtilities.md)[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)
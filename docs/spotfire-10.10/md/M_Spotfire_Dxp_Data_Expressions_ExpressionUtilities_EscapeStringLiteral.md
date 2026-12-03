# ExpressionUtilitiesEscapeStringLiteral Method

| ExpressionUtilitiesEscapeStringLiteral Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Escape string literal to be able to use special characters,

            adds escape sequences and " characters to the string.
All "-characters are replace with "" and "-characters are added to the start and end of the string.
Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ExpressionUtilities Class](T_Spotfire_Dxp_Data_Expressions_ExpressionUtilities.md)[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)
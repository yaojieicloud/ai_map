# ExpressionUtilitiesEscapeStringLiteral Method

| ExpressionUtilitiesEscapeStringLiteral Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Escape string literal to be able to use special characters,

            adds escape sequences and " characters to the string.
All "-characters are replace with "" and "-characters are added to the start and end of the string.
Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ExpressionUtilities Class](T_Spotfire_Dxp_Data_Expressions_ExpressionUtilities.md)[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)
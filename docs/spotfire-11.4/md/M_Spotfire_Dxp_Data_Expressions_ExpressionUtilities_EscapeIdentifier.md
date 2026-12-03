# ExpressionUtilitiesEscapeIdentifier Method

| ExpressionUtilitiesEscapeIdentifier Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Escapes an identifier (a column/hierarchy/view name)

            to be able to use special characters.
Replaces all ']' characters with ']]' and adds '[' to the beginning and ']' to the end of the string.
Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public static string EscapeIdentifier( string identifier )
```

##### Parameters
identifierType:SystemStringThe unescaped identifier.
##### Return Value
Type:StringThe escaped identifier.
## Examples

---
EscapeIdentifier("a]") gives the result "[a]]]"
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ExpressionUtilities Class](T_Spotfire_Dxp_Data_Expressions_ExpressionUtilities.md)[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)
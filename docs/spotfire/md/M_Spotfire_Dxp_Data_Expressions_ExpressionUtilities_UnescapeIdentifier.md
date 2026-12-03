# ExpressionUtilitiesUnescapeIdentifier Method

| ExpressionUtilitiesUnescapeIdentifier Method | Spotfire 15.1 API Reference |
| --- | --- |
Unescape an identifier (a column/hierarchy/view name).
Removes the '[' and ']' characters at the beginning and end of the string and replaces all occurrences of ']]' with a single ']' character.
Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static string UnescapeIdentifier( string identifier )
```

##### Parameters
identifierType:SystemStringThe escaped identifier.
##### Return Value
Type:StringThe unescaped identifier.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the identifier does not start with '[' and ends with ']'. |

## Remarks

---
The identifier must start with the '[' character and end with the

            ']' character.
## Examples

---
UnescapeIdentifier("[a]]]") gives the result "a]"
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ExpressionUtilities Class](T_Spotfire_Dxp_Data_Expressions_ExpressionUtilities.md)[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)
# ExpressionUtilitiesUnescapeIdentifier Method

| ExpressionUtilitiesUnescapeIdentifier Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Unescape an identifier (a column/hierarchy/view name).
Removes the '[' and ']' characters at the beginning and end of the string and replaces all occurrences of ']]' with a single ']' character.
Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ExpressionUtilities Class](T_Spotfire_Dxp_Data_Expressions_ExpressionUtilities.md)[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)
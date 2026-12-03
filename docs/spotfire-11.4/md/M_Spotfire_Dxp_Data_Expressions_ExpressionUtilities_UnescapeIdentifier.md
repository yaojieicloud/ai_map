# ExpressionUtilitiesUnescapeIdentifier Method

| ExpressionUtilitiesUnescapeIdentifier Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Unescape an identifier (a column/hierarchy/view name).
Removes the '[' and ']' characters at the beginning and end of the string and replaces all occurrences of ']]' with a single ']' character.
Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ExpressionUtilities Class](T_Spotfire_Dxp_Data_Expressions_ExpressionUtilities.md)[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)
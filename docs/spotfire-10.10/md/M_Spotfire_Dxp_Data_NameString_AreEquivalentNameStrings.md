# NameStringAreEquivalentNameStrings Method

| NameStringAreEquivalentNameStrings Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tests if two unnormalized strings represent the same name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static bool AreEquivalentNameStrings( string s1, string s2 )
```

##### Parameters
s1Type:SystemStringThe first string.s2Type:SystemStringThe second string.
##### Return Value
Type:BooleanTrue if the strings are equivalent.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If one of the arguments cannot be converted to a normalized name string. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[NameString Class](T_Spotfire_Dxp_Data_NameString.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
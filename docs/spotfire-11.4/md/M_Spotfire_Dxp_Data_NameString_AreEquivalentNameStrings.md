# NameStringAreEquivalentNameStrings Method

| NameStringAreEquivalentNameStrings Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tests if two unnormalized strings represent the same name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[NameString Class](T_Spotfire_Dxp_Data_NameString.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
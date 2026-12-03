# NameStringCreateUniqueName Method

| NameStringCreateUniqueName Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Makes a suggested name string unique within a collection

            by appending a suffix. Truncates the suggested name if it is too long

            for a name string, and normalizes the name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static string CreateUniqueName( string suggestedName, IEnumerable<string> takenNames )
```

##### Parameters
suggestedNameType:SystemStringThe suggested name.takenNamesType:System.Collections.GenericIEnumerableStringThe set of names.
##### Return Value
Type:StringA unique name string.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[NameString Class](T_Spotfire_Dxp_Data_NameString.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
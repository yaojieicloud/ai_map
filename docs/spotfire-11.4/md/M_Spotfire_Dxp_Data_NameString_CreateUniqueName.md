# NameStringCreateUniqueName Method

| NameStringCreateUniqueName Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Makes a suggested name string unique within a collection

            by appending a suffix. Truncates the suggested name if it is too long

            for a name string, and normalizes the name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[NameString Class](T_Spotfire_Dxp_Data_NameString.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
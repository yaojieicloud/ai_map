# NameStringCreateUniqueNameCollection Method

| NameStringCreateUniqueNameCollection Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a collection of unique and normalized name strings 

            from a given set of original names.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static IList<string> CreateUniqueNameCollection( string defaultName, IEnumerable<string> originalNames )
```

##### Parameters
defaultNameType:SystemStringThe name to use for null or empty names.originalNamesType:System.Collections.GenericIEnumerableStringThe original names.
##### Return Value
Type:IListStringA list of normalized and unique name strings.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[NameString Class](T_Spotfire_Dxp_Data_NameString.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
# DataColumnCollectionRemove Method (IEnumerableString)

| DataColumnCollectionRemove Method (IEnumerableString) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Remove the columns with the given names.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Remove( IEnumerable<string> names )
```

##### Parameters
namesType:System.Collections.GenericIEnumerableStringThe names of the columns to remove.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if one of the columns with the given name does not exist. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)Remove Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
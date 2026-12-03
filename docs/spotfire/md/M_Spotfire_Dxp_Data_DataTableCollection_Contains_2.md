# DataTableCollectionContains Method (String)

| DataTableCollectionContains Method (String) | Spotfire 15.1 API Reference |
| --- | --- |
Check if a table with the givennameexists in the

            collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Contains( string name )
```

##### Parameters
nameType:SystemStringThe name of a table to check if it exists in

            the collection.
##### Return Value
Type:BooleanTrue if there exists a table with the givennamein

            the collection, false otherwise.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if thenameis null or the empty string. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)Contains Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
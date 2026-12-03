# DataTableCollectionContains Method (String)

| DataTableCollectionContains Method (String) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Check if a table with the givennameexists in the

            collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)Contains Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
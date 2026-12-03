# DataTableCollectionContains Method (String)

| DataTableCollectionContains Method (String) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Check if a table with the givennameexists in the

            collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)Contains Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
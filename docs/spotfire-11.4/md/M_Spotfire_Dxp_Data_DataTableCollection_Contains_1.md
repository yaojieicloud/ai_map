# DataTableCollectionContains Method (Guid)

| DataTableCollectionContains Method (Guid) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Check if a table with the givenidexists in the

            collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool Contains( Guid id )
```

##### Parameters
idType:SystemGuidThe id to search for.
##### Return Value
Type:BooleanTrue if there exists a table with the givenidin

            the collection, false otherwise.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if theidis null. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)Contains Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
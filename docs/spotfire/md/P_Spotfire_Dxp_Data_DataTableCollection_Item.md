# DataTableCollectionItem Property (Guid)

| DataTableCollectionItem Property (Guid) | Spotfire 15.1 API Reference |
| --- | --- |
Gets the table with the givenGuidid.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataTable this[ Guid id ] { get; }
```

##### Parameters
idType:SystemGuidThe id of the table.
##### Return Value
Type:[DataTable](T_Spotfire_Dxp_Data_DataTable.md)The table with the givenid.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if no table with the givenidis present in the collection. |
| ArgumentException | Thrown if theidis null. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)Item Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
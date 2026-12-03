# DataTableCollectionDefaultTableReference Property

| DataTableCollectionDefaultTableReference Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the current default table. The value may not be set

            to null but will be null when there are no tables in the collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataTable DefaultTableReference { get; set; }
```

##### Property Value
Type:[DataTable](T_Spotfire_Dxp_Data_DataTable.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the data table does not exist in the[Tables](P_Spotfire_Dxp_Data_DataManager_Tables.md)collection |

## Remarks

---
If the current active table is needed, instead use the[ActiveDataTableReference](P_Spotfire_Dxp_Application_Document_ActiveDataTableReference.md)property.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
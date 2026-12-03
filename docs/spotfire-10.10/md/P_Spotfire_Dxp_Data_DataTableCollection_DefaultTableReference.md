# DataTableCollectionDefaultTableReference Property

| DataTableCollectionDefaultTableReference Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the current default table. The value may not be set

            to null but will be null when there are no tables in the collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
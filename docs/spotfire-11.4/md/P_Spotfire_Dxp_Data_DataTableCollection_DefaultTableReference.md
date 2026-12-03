# DataTableCollectionDefaultTableReference Property

| DataTableCollectionDefaultTableReference Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the current default table. The value may not be set

            to null but will be null when there are no tables in the collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
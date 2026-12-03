# DataTableReloadLinkedData Method

| DataTableReloadLinkedData Method | Spotfire 15.1 API Reference |
| --- | --- |
Reloads only linked data in this data table.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void ReloadLinkedData()
```

## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the data table is embedded or cannot be reloaded. |

## Remarks

---

Reloading only linked data is not possible for an embedded data table, and might not be possible if the data table contains parts that cannot be reloaded, such as clipboard data, or data sources that have been set to store their data.

For more fine-grained control over data reloading, use the DataOperation API on the SourceView

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)[DataTableCanReloadLinkedData](M_Spotfire_Dxp_Data_DataTable_CanReloadLinkedData.md)[DataTableReloadAllData](M_Spotfire_Dxp_Data_DataTable_ReloadAllData.md)[DataTableRefreshOnDemandData](M_Spotfire_Dxp_Data_DataTable_RefreshOnDemandData.md)[DataTableCollectionReloadLinkedData(IEnumerableDataTable)](M_Spotfire_Dxp_Data_DataTableCollection_ReloadLinkedData_1.md)[DataOperationReload](M_Spotfire_Dxp_Data_DataOperations_DataOperation_Reload.md)
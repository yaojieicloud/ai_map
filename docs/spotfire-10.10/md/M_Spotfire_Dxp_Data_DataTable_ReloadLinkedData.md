# DataTableReloadLinkedData Method

| DataTableReloadLinkedData Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Reloads only linked data in this data table.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)[DataTableCanReloadLinkedData](M_Spotfire_Dxp_Data_DataTable_CanReloadLinkedData.md)[DataTableReloadAllData](M_Spotfire_Dxp_Data_DataTable_ReloadAllData.md)[DataTableRefreshOnDemandData](M_Spotfire_Dxp_Data_DataTable_RefreshOnDemandData.md)[DataTableCollectionReloadLinkedData(IEnumerableDataTable)](M_Spotfire_Dxp_Data_DataTableCollection_ReloadLinkedData_1.md)[DataOperationReload](M_Spotfire_Dxp_Data_DataOperations_DataOperation_Reload.md)
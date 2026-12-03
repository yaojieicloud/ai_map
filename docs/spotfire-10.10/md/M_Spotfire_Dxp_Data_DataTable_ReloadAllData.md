# DataTableReloadAllData Method

| DataTableReloadAllData Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Reloads all data in this data table including data sources set to store their data.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void ReloadAllData()
```

## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the data table cannot be reloaded. |

## Remarks

---

Reloading data might not be possible if the data table contains parts that cannot be reloaded, such as clipboard data.

For more fine-grained control over data reloading, use the DataOperation API on the SourceView

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)[DataTableCanReloadAllData](M_Spotfire_Dxp_Data_DataTable_CanReloadAllData.md)[DataTableReloadLinkedData](M_Spotfire_Dxp_Data_DataTable_ReloadLinkedData.md)[DataTableRefreshOnDemandData](M_Spotfire_Dxp_Data_DataTable_RefreshOnDemandData.md)[DataTableCollectionReloadAllData(IEnumerableDataTable)](M_Spotfire_Dxp_Data_DataTableCollection_ReloadAllData_1.md)[DataOperationReload](M_Spotfire_Dxp_Data_DataOperations_DataOperation_Reload.md)
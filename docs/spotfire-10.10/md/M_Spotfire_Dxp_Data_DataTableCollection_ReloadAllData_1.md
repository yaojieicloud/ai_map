# DataTableCollectionReloadAllData Method (IEnumerableDataTable)

| DataTableCollectionReloadAllData Method (IEnumerableDataTable) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Reloads all data in the specified data tables, including embedded data tables and data sources set to store their data.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void ReloadAllData( IEnumerable<DataTable> tables )
```

##### Parameters
tablesType:System.Collections.GenericIEnumerable[DataTable](T_Spotfire_Dxp_Data_DataTable.md)The data tables to reload.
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
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)ReloadAllData Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)[DataTableCollectionReloadLinkedData(IEnumerableDataTable)](M_Spotfire_Dxp_Data_DataTableCollection_ReloadLinkedData_1.md)[DataTableCollectionRefreshOnDemandData(IEnumerableDataTable)](M_Spotfire_Dxp_Data_DataTableCollection_RefreshOnDemandData_2.md)[DataTableReloadAllData](M_Spotfire_Dxp_Data_DataTable_ReloadAllData.md)
# DataTableCollectionReloadLinkedData Method (IEnumerableDataTable)

| DataTableCollectionReloadLinkedData Method (IEnumerableDataTable) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Reloads only linked data in the specified data tables. Embedded data tables and data sources set to store their

            data will be ignored.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void ReloadLinkedData( IEnumerable<DataTable> tables )
```

##### Parameters
tablesType:System.Collections.GenericIEnumerable[DataTable](T_Spotfire_Dxp_Data_DataTable.md)The data tables to reload.
## Remarks

---

Reloading only linked data is not possible for an embedded data table, and might not be possible if the data table contains parts that cannot be reloaded, such as clipboard data, or data sources that have been set to store their data.

For more fine-grained control over data reloading, use the DataOperation API on the SourceView

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)ReloadLinkedData Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)[DataTableCollectionReloadAllData(IEnumerableDataTable)](M_Spotfire_Dxp_Data_DataTableCollection_ReloadAllData_1.md)[DataTableCollectionRefreshOnDemandData(IEnumerableDataTable)](M_Spotfire_Dxp_Data_DataTableCollection_RefreshOnDemandData_2.md)[DataTableReloadLinkedData](M_Spotfire_Dxp_Data_DataTable_ReloadLinkedData.md)
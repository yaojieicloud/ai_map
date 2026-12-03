# DataTableCollectionCanReloadLinkedData Method (IEnumerableDataTable)

| DataTableCollectionCanReloadLinkedData Method (IEnumerableDataTable) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a value indicating whether any of the specified data tables can be reloaded using the[ReloadLinkedData(IEnumerableDataTable)](M_Spotfire_Dxp_Data_DataTableCollection_ReloadLinkedData_1.md)method.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool CanReloadLinkedData( IEnumerable<DataTable> tables )
```

##### Parameters
tablesType:System.Collections.GenericIEnumerable[DataTable](T_Spotfire_Dxp_Data_DataTable.md)The data tables to reload.
##### Return Value
Type:BooleanTrue if any data table can be reloaded; false otherwise.
## Remarks

---
Reloading only linked data is not possible for embedded data tables, and might not be possible if the

            data table contains parts that cannot be reloaded, such as clipboard data, or data sources that have been set to

            store their data.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)CanReloadLinkedData Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
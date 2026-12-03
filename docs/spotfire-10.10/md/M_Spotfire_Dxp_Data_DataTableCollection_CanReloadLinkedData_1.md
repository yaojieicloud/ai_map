# DataTableCollectionCanReloadLinkedData Method (IEnumerableDataTable)

| DataTableCollectionCanReloadLinkedData Method (IEnumerableDataTable) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets a value indicating whether any of the specified data tables can be reloaded using the[ReloadLinkedData(IEnumerableDataTable)](M_Spotfire_Dxp_Data_DataTableCollection_ReloadLinkedData_1.md)method.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)CanReloadLinkedData Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)